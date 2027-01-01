"""Deterministic, database-independent session lifecycle manager for Shakti ML Phase 4.4.

Implements:
- `SessionStore` Protocol (injectable storage boundary per ADR-0018).
- `InMemorySessionStore` (thread-safe in-memory store for unit tests/local dev only;
  not durable production persistence).
- `SessionManager` (creation, runtime expiry/rollover, owner isolation, sliding TTL
  with absolute 24h cap per ADR-0019, atomic CAS concurrency, bounded 1-entry
  idempotency replay, and atomic reset).

No database drivers, Supabase, MongoDB, Redis, ambient clocks, or Phase 4.5
orchestration are permitted in this module.
"""

from __future__ import annotations

import threading
import uuid
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Callable, Protocol

from ml.src.conversation.schemas import (
    SUPPORTED_SCHEMA_VERSION,
    ConversationRetrievalContext,
    ConversationState,
    OwnerType,
    Phase5Handoff,
    SessionPolicyConfig,
    SessionStatus,
)
from ml.src.conversation.state_validator import (
    StateValidationError,
    compute_expected_expires_at,
    parse_utc_timestamp,
    validate_conversation_state,
    validate_phase5_handoff,
    validate_policy_config,
)


class SessionError(Exception):
    """Base error for Phase 4.4 session lifecycle operations."""


class SessionNotFoundError(SessionError):
    """Raised when the requested session_id does not exist in the store."""


class UnauthorizedSessionAccessError(SessionError):
    """Raised when (owner_type, owner_id) does not match the stored session owner."""


class DuplicateSessionError(SessionError):
    """Raised when creating a session with an already-existing session_id."""


class ConcurrencyConflictError(SessionError):
    """Raised when atomic compare-and-swap detects a version mismatch."""

    def __init__(self, expected_version: int, actual_version: int) -> None:
        self.expected_version = expected_version
        self.actual_version = actual_version
        super().__init__(
            f"Optimistic concurrency conflict: expected version {expected_version}, actual version {actual_version}"
        )


class SessionLifecycleStatus(str, Enum):
    CREATED = "CREATED"
    ACTIVE = "ACTIVE"
    COMMITTED = "COMMITTED"
    EXPIRED_ROLLED_OVER = "EXPIRED_ROLLED_OVER"
    IDEMPOTENT_REPLAY = "IDEMPOTENT_REPLAY"
    IDEMPOTENT_REPLAY_NO_PAYLOAD = "IDEMPOTENT_REPLAY_NO_PAYLOAD"
    RESET_COMPLETED = "RESET_COMPLETED"


@dataclass(frozen=True)
class StoredSessionRecord:
    """Store record pairing a validated ConversationState with a bounded 1-entry replay cache."""

    state: ConversationState
    cached_handoff: Phase5Handoff | None = None


@dataclass(frozen=True)
class SessionLifecycleResult:
    status: SessionLifecycleStatus
    state: ConversationState
    active_session_id: str
    active_conversation_id: str
    expired_state: ConversationState | None = None
    previous_state: ConversationState | None = None
    replayed_handoff: Phase5Handoff | None = None
    reason: str = ""


def _clone_state(state: ConversationState) -> ConversationState:
    return ConversationState.from_dict(deepcopy(state.to_dict()))


def _clone_handoff(handoff: Phase5Handoff | None) -> Phase5Handoff | None:
    if handoff is None:
        return None
    return Phase5Handoff.from_dict(deepcopy(handoff.to_dict()))


def _clone_record(record: StoredSessionRecord) -> StoredSessionRecord:
    return StoredSessionRecord(
        state=_clone_state(record.state),
        cached_handoff=_clone_handoff(record.cached_handoff),
    )


def _validate_record(record: StoredSessionRecord, policy: SessionPolicyConfig) -> StoredSessionRecord:
    validated_state = validate_conversation_state(record.state, policy=policy)
    validated_handoff = (
        validate_phase5_handoff(record.cached_handoff, policy=policy)
        if record.cached_handoff is not None
        else None
    )
    return StoredSessionRecord(state=validated_state, cached_handoff=validated_handoff)


def _is_strict_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _parse_utc_now(now: datetime | str) -> tuple[datetime, str]:
    if isinstance(now, datetime):
        if now.tzinfo is None or now.utcoffset() is None:
            raise StateValidationError("now must be timezone-aware (naive datetime rejected)")
        dt = now.astimezone(timezone.utc)
        return dt, dt.isoformat()
    if isinstance(now, str):
        dt = parse_utc_timestamp(now, "now")
        return dt, dt.isoformat()
    raise StateValidationError("now must be a timezone-aware datetime or ISO-8601 UTC string")


def _normalize_owner(owner_type: OwnerType | str, owner_id: str) -> tuple[OwnerType, str]:
    if isinstance(owner_type, OwnerType):
        norm_type = owner_type
    elif isinstance(owner_type, str):
        try:
            norm_type = OwnerType(owner_type)
        except ValueError as exc:
            raise StateValidationError(f"Invalid owner_type: {owner_type!r}") from exc
    else:
        raise StateValidationError("owner_type must be an OwnerType or valid string")

    if not isinstance(owner_id, str) or not owner_id.strip():
        raise StateValidationError("owner_id must be a non-empty string")
    return norm_type, owner_id


def _owner_pair(state: ConversationState) -> tuple[OwnerType, str]:
    o_type = state.owner_type if isinstance(state.owner_type, OwnerType) else OwnerType(str(state.owner_type))
    return o_type, state.owner_id


class SessionStore(Protocol):
    """Injectable storage boundary for Phase 4.4 session lifecycle (ADR-0018)."""

    def create(self, record: StoredSessionRecord, *, policy: SessionPolicyConfig) -> StoredSessionRecord: ...

    def get(self, session_id: str, *, policy: SessionPolicyConfig) -> StoredSessionRecord | None: ...

    def compare_and_swap(
        self,
        session_id: str,
        expected_version: int,
        new_record: StoredSessionRecord,
        *,
        policy: SessionPolicyConfig,
    ) -> StoredSessionRecord: ...

    def rotate_session(
        self,
        old_session_id: str,
        expected_version: int,
        terminal_record: StoredSessionRecord,
        replacement_record: StoredSessionRecord,
        *,
        policy: SessionPolicyConfig,
    ) -> tuple[StoredSessionRecord, StoredSessionRecord]: ...


class InMemorySessionStore:
    """Thread-safe in-memory SessionStore for deterministic unit tests and local dev ONLY.

    Not durable production persistence. Never shares mutable object references
    across caller and store boundaries.
    """

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._records: dict[str, StoredSessionRecord] = {}

    def create(self, record: StoredSessionRecord, *, policy: SessionPolicyConfig) -> StoredSessionRecord:
        validated = _validate_record(_clone_record(record), policy)
        sid = validated.state.session_id
        with self._lock:
            if sid in self._records:
                raise DuplicateSessionError(f"Session already exists: {sid}")
            self._records[sid] = _clone_record(validated)
            return _clone_record(validated)

    def get(self, session_id: str, *, policy: SessionPolicyConfig) -> StoredSessionRecord | None:
        with self._lock:
            stored = self._records.get(session_id)
            if stored is None:
                return None
            validated = _validate_record(_clone_record(stored), policy)
            return _clone_record(validated)

    def compare_and_swap(
        self,
        session_id: str,
        expected_version: int,
        new_record: StoredSessionRecord,
        *,
        policy: SessionPolicyConfig,
    ) -> StoredSessionRecord:
        if not _is_strict_int(expected_version) or expected_version < 1:
            raise StateValidationError("expected_version must be a strict integer >= 1")
        validated = _validate_record(_clone_record(new_record), policy)
        if validated.state.session_id != session_id:
            raise StateValidationError(
                f"Record session_id {validated.state.session_id!r} does not match CAS key {session_id!r}"
            )
        with self._lock:
            current = self._records.get(session_id)
            if current is None:
                raise SessionNotFoundError(f"Session not found: {session_id}")
            if current.state.version != expected_version:
                raise ConcurrencyConflictError(expected_version, current.state.version)
            self._records[session_id] = _clone_record(validated)
            return _clone_record(validated)

    def rotate_session(
        self,
        old_session_id: str,
        expected_version: int,
        terminal_record: StoredSessionRecord,
        replacement_record: StoredSessionRecord,
        *,
        policy: SessionPolicyConfig,
    ) -> tuple[StoredSessionRecord, StoredSessionRecord]:
        if not _is_strict_int(expected_version) or expected_version < 1:
            raise StateValidationError("expected_version must be a strict integer >= 1")
        val_terminal = _validate_record(_clone_record(terminal_record), policy)
        val_replacement = _validate_record(_clone_record(replacement_record), policy)
        if val_terminal.state.session_id != old_session_id:
            raise StateValidationError(
                f"Terminal record session_id {val_terminal.state.session_id!r} does not match {old_session_id!r}"
            )
        new_sid = val_replacement.state.session_id
        if new_sid == old_session_id:
            raise StateValidationError("Replacement session_id must differ from old_session_id")
        term_status = (
            val_terminal.state.session_status
            if isinstance(val_terminal.state.session_status, SessionStatus)
            else SessionStatus(str(val_terminal.state.session_status))
        )
        if term_status not in {SessionStatus.EXPIRED, SessionStatus.RESET, SessionStatus.CLOSED}:
            raise StateValidationError(
                f"rotate_session requires terminal old status (EXPIRED/RESET/CLOSED), got {term_status.value!r}"
            )
        if not _is_strict_int(val_terminal.state.version) or val_terminal.state.version < 2:
            raise StateValidationError(
                f"rotate_session requires terminal record version >= 2, got {val_terminal.state.version!r}"
            )
        if val_terminal.state.last_idempotency_key is not None or val_terminal.cached_handoff is not None:
            raise StateValidationError(
                "rotate_session terminal record must clear last_idempotency_key and cached_handoff"
            )
        repl_status = (
            val_replacement.state.session_status
            if isinstance(val_replacement.state.session_status, SessionStatus)
            else SessionStatus(str(val_replacement.state.session_status))
        )
        if repl_status != SessionStatus.ACTIVE or val_replacement.state.version != 1:
            raise StateValidationError("rotate_session requires replacement record to be ACTIVE with version=1")
        with self._lock:
            current = self._records.get(old_session_id)
            if current is None:
                raise SessionNotFoundError(f"Session not found: {old_session_id}")
            if current.state.version != expected_version:
                raise ConcurrencyConflictError(expected_version, current.state.version)
            if val_terminal.state.version != expected_version + 1:
                raise StateValidationError(
                    f"rotate_session requires terminal record version == expected_version + 1 ({expected_version + 1}), "
                    f"got {val_terminal.state.version!r}"
                )
            cur_owner = _owner_pair(current.state)
            if _owner_pair(val_terminal.state) != cur_owner:
                raise UnauthorizedSessionAccessError("Terminal session owner must match current session owner")
            if val_terminal.state.conversation_id != current.state.conversation_id:
                raise StateValidationError("Terminal record cannot alter conversation_id")
            cur_created = parse_utc_timestamp(current.state.created_at, "current.created_at")
            term_created = parse_utc_timestamp(val_terminal.state.created_at, "terminal.created_at")
            if term_created != cur_created:
                raise StateValidationError("Terminal record cannot alter created_at")
            if _owner_pair(val_replacement.state) != cur_owner:
                raise UnauthorizedSessionAccessError("Replacement session owner must match current session owner")
            if new_sid in self._records:
                raise DuplicateSessionError(f"Replacement session already exists: {new_sid}")
            self._records[old_session_id] = _clone_record(val_terminal)
            self._records[new_sid] = _clone_record(val_replacement)
            return _clone_record(val_terminal), _clone_record(val_replacement)


class SessionManager:
    """Manages session creation, runtime expiry/rollover, owner isolation, CAS, idempotency, and reset."""

    def __init__(
        self,
        store: SessionStore,
        *,
        policy: SessionPolicyConfig | None = None,
        id_factory: Callable[[str], str] | None = None,
    ) -> None:
        self._store = store
        self.policy = validate_policy_config(policy or SessionPolicyConfig())
        self._id_lock = threading.Lock()
        self._id_seq = 0
        self._id_factory = id_factory or self._default_id_factory

    def _default_id_factory(self, prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:16]}"

    def _assert_owner(
        self,
        state: ConversationState,
        owner_type: OwnerType | str,
        owner_id: str,
    ) -> tuple[OwnerType, str]:
        req_type, req_id = _normalize_owner(owner_type, owner_id)
        stored_type = (
            state.owner_type if isinstance(state.owner_type, OwnerType) else OwnerType(str(state.owner_type))
        )
        if stored_type != req_type or state.owner_id != req_id:
            raise UnauthorizedSessionAccessError("Session access denied for the supplied owner identity")
        return req_type, req_id

    def _build_clean_state(
        self,
        *,
        session_id: str,
        conversation_id: str,
        owner_type: OwnerType,
        owner_id: str,
        now_dt: datetime,
        now_iso: str,
    ) -> ConversationState:
        expires_iso = compute_expected_expires_at(now_dt, now_dt, self.policy).isoformat()
        state = ConversationState(
            conversation_id=conversation_id,
            session_id=session_id,
            owner_type=owner_type,
            owner_id=owner_id,
            session_status=SessionStatus.ACTIVE,
            version=1,
            current_intent=None,
            current_intent_id=None,
            previous_intent=None,
            current_topic=None,
            slots={},
            resolved_fields=[],
            unresolved_fields=[],
            pending_clarification=None,
            retrieval_context=ConversationRetrievalContext(),
            last_idempotency_key=None,
            last_turn_id=None,
            created_at=now_iso,
            updated_at=now_iso,
            last_active_at=now_iso,
            expires_at=expires_iso,
            schema_version=SUPPORTED_SCHEMA_VERSION,
        )
        return validate_conversation_state(state, policy=self.policy)

    def _rollover_expired_session(
        self,
        stored: StoredSessionRecord,
        *,
        owner_type: OwnerType,
        owner_id: str,
        now_dt: datetime,
        now_iso: str,
        new_session_id: str | None = None,
        new_conversation_id: str | None = None,
    ) -> SessionLifecycleResult:
        old_state = _clone_state(stored.state)
        created_dt = parse_utc_timestamp(old_state.created_at, "created_at")
        last_active_dt = parse_utc_timestamp(old_state.last_active_at, "last_active_at")
        old_state.session_status = SessionStatus.EXPIRED
        old_state.version = old_state.version + 1
        old_state.pending_clarification = None
        old_state.last_idempotency_key = None
        old_state.updated_at = max(now_dt, created_dt).isoformat()
        old_state.expires_at = compute_expected_expires_at(created_dt, last_active_dt, self.policy).isoformat()

        fresh_sid = new_session_id or self._id_factory("sess")
        fresh_cid = new_conversation_id or self._id_factory("conv")
        fresh_state = self._build_clean_state(
            session_id=fresh_sid,
            conversation_id=fresh_cid,
            owner_type=owner_type,
            owner_id=owner_id,
            now_dt=now_dt,
            now_iso=now_iso,
        )
        expired_record, created_record = self._store.rotate_session(
            old_state.session_id,
            stored.state.version,
            StoredSessionRecord(state=old_state, cached_handoff=None),
            StoredSessionRecord(state=fresh_state, cached_handoff=None),
            policy=self.policy,
        )
        return SessionLifecycleResult(
            status=SessionLifecycleStatus.EXPIRED_ROLLED_OVER,
            state=created_record.state,
            active_session_id=created_record.state.session_id,
            active_conversation_id=created_record.state.conversation_id,
            expired_state=expired_record.state,
            reason="Session expired at or after expires_at; rotated to a clean ACTIVE v1 session.",
        )

    def create_session(
        self,
        *,
        owner_type: OwnerType | str,
        owner_id: str,
        now: datetime | str,
        session_id: str | None = None,
        conversation_id: str | None = None,
    ) -> SessionLifecycleResult:
        req_type, req_id = _normalize_owner(owner_type, owner_id)
        now_dt, now_iso = _parse_utc_now(now)
        sid = session_id or self._id_factory("sess")
        cid = conversation_id or self._id_factory("conv")
        clean = self._build_clean_state(
            session_id=sid,
            conversation_id=cid,
            owner_type=req_type,
            owner_id=req_id,
            now_dt=now_dt,
            now_iso=now_iso,
        )
        created = self._store.create(StoredSessionRecord(state=clean, cached_handoff=None), policy=self.policy)
        return SessionLifecycleResult(
            status=SessionLifecycleStatus.CREATED,
            state=created.state,
            active_session_id=created.state.session_id,
            active_conversation_id=created.state.conversation_id,
            reason="Created clean ACTIVE v1 session.",
        )

    def load_session(
        self,
        *,
        session_id: str,
        owner_type: OwnerType | str,
        owner_id: str,
        now: datetime | str,
        new_session_id: str | None = None,
        new_conversation_id: str | None = None,
    ) -> SessionLifecycleResult:
        now_dt, now_iso = _parse_utc_now(now)
        stored = self._store.get(session_id, policy=self.policy)
        if stored is None:
            raise SessionNotFoundError(f"Session not found: {session_id}")
        req_type, req_id = self._assert_owner(stored.state, owner_type, owner_id)

        if stored.state.session_status in {SessionStatus.RESET, SessionStatus.CLOSED, SessionStatus.EXPIRED, "RESET", "CLOSED", "EXPIRED"}:
            raise SessionError(f"Session {session_id} is closed/terminal ({stored.state.session_status})")
        expires_dt = parse_utc_timestamp(stored.state.expires_at, "expires_at")
        if now_dt >= expires_dt:
            return self._rollover_expired_session(
                stored,
                owner_type=req_type,
                owner_id=req_id,
                now_dt=now_dt,
                now_iso=now_iso,
                new_session_id=new_session_id,
                new_conversation_id=new_conversation_id,
            )

        return SessionLifecycleResult(
            status=SessionLifecycleStatus.ACTIVE,
            state=stored.state,
            active_session_id=stored.state.session_id,
            active_conversation_id=stored.state.conversation_id,
            reason="Loaded active session without sliding TTL.",
        )

    def commit_turn(
        self,
        *,
        session_id: str,
        owner_type: OwnerType | str,
        owner_id: str,
        candidate_state: ConversationState,
        expected_version: int,
        now: datetime | str,
        idempotency_key: str | None = None,
        handoff: Phase5Handoff | None = None,
        new_session_id: str | None = None,
        new_conversation_id: str | None = None,
    ) -> SessionLifecycleResult:
        if not _is_strict_int(expected_version) or expected_version < 1:
            raise StateValidationError("expected_version must be a strict integer >= 1")
        now_dt, now_iso = _parse_utc_now(now)

        if idempotency_key is not None:
            if not isinstance(idempotency_key, str) or not idempotency_key.strip() or len(idempotency_key) > 128:
                raise StateValidationError("idempotency_key must be a non-empty string <= 128 chars")

        stored = self._store.get(session_id, policy=self.policy)
        if stored is None:
            raise SessionNotFoundError(f"Session not found: {session_id}")
        req_type, req_id = self._assert_owner(stored.state, owner_type, owner_id)

        if stored.state.session_status in {SessionStatus.RESET, SessionStatus.CLOSED, SessionStatus.EXPIRED, "RESET", "CLOSED", "EXPIRED"}:
            raise SessionError(f"Session {session_id} is closed/terminal ({stored.state.session_status})")
        expires_dt = parse_utc_timestamp(stored.state.expires_at, "expires_at")
        if now_dt >= expires_dt:
            return self._rollover_expired_session(
                stored,
                owner_type=req_type,
                owner_id=req_id,
                now_dt=now_dt,
                now_iso=now_iso,
                new_session_id=new_session_id,
                new_conversation_id=new_conversation_id,
            )

        if idempotency_key is not None and stored.state.last_idempotency_key == idempotency_key:
            if stored.cached_handoff is not None:
                return SessionLifecycleResult(
                    status=SessionLifecycleStatus.IDEMPOTENT_REPLAY,
                    state=stored.state,
                    active_session_id=stored.state.session_id,
                    active_conversation_id=stored.state.conversation_id,
                    replayed_handoff=_clone_handoff(stored.cached_handoff),
                    reason="Replayed cached Phase5Handoff for matching idempotency_key without mutating state.",
                )
            return SessionLifecycleResult(
                status=SessionLifecycleStatus.IDEMPOTENT_REPLAY_NO_PAYLOAD,
                state=stored.state,
                active_session_id=stored.state.session_id,
                active_conversation_id=stored.state.conversation_id,
                replayed_handoff=None,
                reason="Matching idempotency_key has no cached Phase5Handoff payload; no second commit performed.",
            )

        if not isinstance(candidate_state, ConversationState):
            raise StateValidationError("candidate_state must be a ConversationState")

        try:
            cand_status = (
                candidate_state.session_status
                if isinstance(candidate_state.session_status, SessionStatus)
                else SessionStatus(str(candidate_state.session_status))
            )
        except ValueError as exc:
            raise StateValidationError(f"Invalid session_status: {candidate_state.session_status!r}") from exc
        if cand_status in {SessionStatus.RESET, SessionStatus.CLOSED, SessionStatus.EXPIRED}:
            raise StateValidationError(
                f"commit_turn cannot transition session_status to terminal state {cand_status.value!r}"
            )

        # Reject identity, owner, or created_at tampering
        cand_owner_type = (
            candidate_state.owner_type
            if isinstance(candidate_state.owner_type, OwnerType)
            else OwnerType(str(candidate_state.owner_type))
        )
        if candidate_state.session_id != stored.state.session_id:
            raise StateValidationError("candidate_state cannot alter session_id")
        if candidate_state.conversation_id != stored.state.conversation_id:
            raise StateValidationError("candidate_state cannot alter conversation_id")
        if cand_owner_type != req_type or candidate_state.owner_id != req_id:
            raise StateValidationError("candidate_state cannot alter owner_type or owner_id")

        stored_created_dt = parse_utc_timestamp(stored.state.created_at, "stored.created_at")
        cand_created_dt = parse_utc_timestamp(candidate_state.created_at, "candidate.created_at")
        if cand_created_dt != stored_created_dt:
            raise StateValidationError("candidate_state cannot alter created_at")

        next_state = _clone_state(candidate_state)
        next_state.version = stored.state.version + 1
        next_state.updated_at = now_iso
        next_state.last_active_at = now_iso
        next_state.expires_at = compute_expected_expires_at(stored_created_dt, now_dt, self.policy).isoformat()
        next_state.last_idempotency_key = idempotency_key

        next_state = validate_conversation_state(next_state, policy=self.policy)

        validated_handoff: Phase5Handoff | None = None
        if idempotency_key is not None and handoff is not None:
            validated_handoff = validate_phase5_handoff(_clone_handoff(handoff), policy=self.policy)
            if validated_handoff.conversation_id != next_state.conversation_id:
                raise StateValidationError("Phase5Handoff.conversation_id does not match committed state")
            if (
                validated_handoff.state_transition_summary.previous_version != stored.state.version
                or validated_handoff.state_transition_summary.new_version != next_state.version
            ):
                raise StateValidationError(
                    "Phase5Handoff.state_transition_summary versions must match actual previous and new versions"
                )

        committed = self._store.compare_and_swap(
            session_id,
            expected_version,
            StoredSessionRecord(state=next_state, cached_handoff=validated_handoff),
            policy=self.policy,
        )
        return SessionLifecycleResult(
            status=SessionLifecycleStatus.COMMITTED,
            state=committed.state,
            active_session_id=committed.state.session_id,
            active_conversation_id=committed.state.conversation_id,
            replayed_handoff=committed.cached_handoff,
            reason="Committed turn with atomic CAS, version increment, and sliding TTL.",
        )

    def reset_session(
        self,
        *,
        session_id: str,
        owner_type: OwnerType | str,
        owner_id: str,
        expected_version: int,
        now: datetime | str,
        new_session_id: str | None = None,
        new_conversation_id: str | None = None,
    ) -> SessionLifecycleResult:
        """Atomically reset an active session, clearing all task context and rotating to a clean ACTIVE v1 session."""
        if not _is_strict_int(expected_version) or expected_version < 1:
            raise StateValidationError("expected_version must be a strict integer >= 1")
        now_dt, now_iso = _parse_utc_now(now)

        stored = self._store.get(session_id, policy=self.policy)
        if stored is None:
            raise SessionNotFoundError(f"Session not found: {session_id}")
        req_type, req_id = self._assert_owner(stored.state, owner_type, owner_id)

        if stored.state.session_status in {SessionStatus.RESET, SessionStatus.CLOSED, SessionStatus.EXPIRED, "RESET", "CLOSED", "EXPIRED"}:
            raise SessionError(f"Session {session_id} is closed/terminal ({stored.state.session_status})")
        expires_dt = parse_utc_timestamp(stored.state.expires_at, "expires_at")
        if now_dt >= expires_dt:
            return self._rollover_expired_session(
                stored,
                owner_type=req_type,
                owner_id=req_id,
                now_dt=now_dt,
                now_iso=now_iso,
                new_session_id=new_session_id,
                new_conversation_id=new_conversation_id,
            )

        stored_created_dt = parse_utc_timestamp(stored.state.created_at, "stored.created_at")
        stored_last_active_dt = parse_utc_timestamp(stored.state.last_active_at, "stored.last_active_at")

        reset_old = _clone_state(stored.state)
        reset_old.session_status = SessionStatus.RESET
        reset_old.version = stored.state.version + 1
        reset_old.current_intent = None
        reset_old.current_intent_id = None
        reset_old.previous_intent = None
        reset_old.current_topic = None
        reset_old.slots = {}
        reset_old.resolved_fields = []
        reset_old.unresolved_fields = []
        reset_old.pending_clarification = None
        reset_old.retrieval_context = ConversationRetrievalContext()
        reset_old.last_idempotency_key = None
        reset_old.updated_at = now_iso
        # Preserve original created_at & last_active_at so reset never extends the old session's TTL cap
        reset_old.expires_at = compute_expected_expires_at(
            stored_created_dt, stored_last_active_dt, self.policy
        ).isoformat()

        fresh_sid = new_session_id or self._id_factory("sess")
        fresh_cid = new_conversation_id or self._id_factory("conv")
        fresh_state = self._build_clean_state(
            session_id=fresh_sid,
            conversation_id=fresh_cid,
            owner_type=req_type,
            owner_id=req_id,
            now_dt=now_dt,
            now_iso=now_iso,
        )
        reset_record, created_record = self._store.rotate_session(
            session_id,
            expected_version,
            StoredSessionRecord(state=reset_old, cached_handoff=None),
            StoredSessionRecord(state=fresh_state, cached_handoff=None),
            policy=self.policy,
        )
        return SessionLifecycleResult(
            status=SessionLifecycleStatus.RESET_COMPLETED,
            state=created_record.state,
            active_session_id=created_record.state.session_id,
            active_conversation_id=created_record.state.conversation_id,
            previous_state=reset_record.state,
            reason="Session atomically reset; task context & replay cache cleared and fresh ACTIVE v1 session created.",
        )
