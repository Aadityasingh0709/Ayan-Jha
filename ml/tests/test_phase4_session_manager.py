"""Focused deterministic unit tests for Shakti ML Phase 4.4 (session lifecycle, TTL, CAS & idempotency)."""

from __future__ import annotations

import threading
from copy import deepcopy
from datetime import datetime, timedelta, timezone

import pytest

from ml.src.conversation import (
    ConcurrencyConflictError,
    ConversationRetrievalContext,
    DuplicateSessionError,
    HandoffStatus,
    InMemorySessionStore,
    OwnerType,
    Phase5Handoff,
    SessionLifecycleStatus,
    SessionManager,
    SessionNotFoundError,
    SessionPolicyConfig,
    SessionStatus,
    SlotProvenance,
    SlotStatus,
    SlotValue,
    StateTransitionSummary,
    StateValidationError,
    StoredSessionRecord,
    TurnAction,
    UnauthorizedSessionAccessError,
    validate_conversation_state,
    validate_phase5_handoff,
)

T0 = datetime(2027, 1, 1, 10, 0, 0, tzinfo=timezone.utc)


def _handoff(conv_id: str, prev_ver: int, new_ver: int, turn_id: str = "turn_0001") -> Phase5Handoff:
    return Phase5Handoff(
        schema_version="1.0.0",
        conversation_id=conv_id,
        turn_id=turn_id,
        message_classification=TurnAction.NEW_TOPIC,
        handoff_status=HandoffStatus.READY_FOR_PROCESSING,
        current_intent_id="I04",
        current_intent_label="TRAVEL_WEATHER",
        resolved_entities={"destination": "Darjeeling"},
        missing_fields=[],
        pending_clarification=None,
        retrieval_context=ConversationRetrievalContext(country_code="IN", region="WB"),
        state_transition_summary=StateTransitionSummary(
            previous_version=prev_ver,
            new_version=new_ver,
            updated_slots=["destination"],
            cleared_slots=[],
        ),
        error=None,
    )


def _with_destination(state, dest: str, ts: str):
    cloned = state.__class__.from_dict(deepcopy(state.to_dict()))
    cloned.current_intent_id = "I04"
    cloned.current_intent = "TRAVEL_WEATHER"
    cloned.current_topic = f"trip_to_{dest.lower()}"
    cloned.slots["destination"] = SlotValue(
        value=dest,
        status=SlotStatus.CONFIRMED,
        provenance=SlotProvenance.USER_EXPLICIT,
        source_turn_id="turn_0001",
        updated_at=ts,
        candidates=[],
    )
    cloned.resolved_fields = ["destination"]
    cloned.retrieval_context = ConversationRetrievalContext(country_code="IN", region="WB")
    return cloned


# 1, 2. Clean ACTIVE session creation & custom policy validation
def test_clean_session_creation_and_custom_policy() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    res = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_42", now=T0)
    assert res.status == SessionLifecycleStatus.CREATED
    s = res.state
    assert s.version == 1
    assert s.session_status == SessionStatus.ACTIVE
    assert s.owner_type == OwnerType.AUTHENTICATED_USER
    assert s.owner_id == "usr_42"
    assert s.current_intent is None and s.current_topic is None
    assert s.slots == {} and s.resolved_fields == [] and s.unresolved_fields == []
    assert s.pending_clarification is None
    assert s.created_at == T0.isoformat()
    assert s.expires_at == (T0 + timedelta(seconds=1800)).isoformat()
    validate_conversation_state(s)

    custom = SessionPolicyConfig(sliding_ttl_seconds=300, max_session_lifetime_seconds=3600, max_clarification_attempts=2)
    mgr_custom = SessionManager(InMemorySessionStore(), policy=custom)
    res2 = mgr_custom.create_session(owner_type=OwnerType.ANONYMOUS_SESSION, owner_id="anon_1", now=T0)
    assert res2.state.expires_at == (T0 + timedelta(seconds=300)).isoformat()

    with pytest.raises(StateValidationError):
        SessionManager(store, policy=SessionPolicyConfig(sliding_ttl_seconds=0))


# 3, 4. Defensive copying & duplicate session creation rejected
def test_store_defensive_copy_and_duplicate_create_rejected() -> None:
    store = InMemorySessionStore()
    policy = SessionPolicyConfig()
    mgr = SessionManager(store, policy=policy)
    created = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_dup_01")

    with pytest.raises(DuplicateSessionError):
        mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_2", now=T0, session_id="sess_dup_01")

    # Mutating returned reference must not mutate stored state
    created.state.slots["destination"] = SlotValue(
        value="Darjeeling", status=SlotStatus.CONFIRMED, provenance=SlotProvenance.USER_EXPLICIT
    )
    loaded = mgr.load_session(session_id="sess_dup_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0 + timedelta(seconds=10))
    assert loaded.state.slots == {}


# 5, 6, 7. Owner isolation (auth & anon) and unknown session
def test_owner_isolation_and_not_found() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_A", now=T0, session_id="sess_auth_01")
    mgr.create_session(owner_type=OwnerType.ANONYMOUS_SESSION, owner_id="anon_A", now=T0, session_id="sess_anon_01")

    with pytest.raises(SessionNotFoundError):
        mgr.load_session(session_id="sess_missing_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_A", now=T0)

    # Wrong owner_id
    with pytest.raises(UnauthorizedSessionAccessError):
        mgr.load_session(session_id="sess_auth_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_B", now=T0)
    # Wrong owner_type on same owner_id
    with pytest.raises(UnauthorizedSessionAccessError):
        mgr.load_session(session_id="sess_anon_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="anon_A", now=T0)

    loaded = mgr.load_session(session_id="sess_auth_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_A", now=T0)
    cand = _with_destination(loaded.state, "Darjeeling", T0.isoformat())
    with pytest.raises(UnauthorizedSessionAccessError):
        mgr.commit_turn(
            session_id="sess_auth_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_B",
            candidate_state=cand,
            expected_version=1,
            now=T0 + timedelta(seconds=5),
            idempotency_key="k1",
        )
    with pytest.raises(UnauthorizedSessionAccessError):
        mgr.reset_session(
            session_id="sess_auth_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_B",
            expected_version=1,
            now=T0 + timedelta(seconds=5),
        )


# 8, 9, 10. Read does not slide TTL; commit slides TTL; 24h absolute cap enforced
def test_read_does_not_slide_ttl_and_commit_enforces_sliding_and_absolute_cap() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_ttl_01", conversation_id="conv_ttl_01")

    # Read at +1000s must NOT change last_active_at or expires_at
    r_read = mgr.load_session(session_id="sess_ttl_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0 + timedelta(seconds=1000))
    assert r_read.state.version == 1
    assert r_read.state.last_active_at == T0.isoformat()
    assert r_read.state.expires_at == (T0 + timedelta(seconds=1800)).isoformat()

    # Commit at +1000s slides expires_at to +2800s
    t1 = T0 + timedelta(seconds=1000)
    cand1 = _with_destination(r_read.state, "Darjeeling", t1.isoformat())
    r_c1 = mgr.commit_turn(
        session_id="sess_ttl_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=cand1,
        expected_version=1,
        now=t1,
        idempotency_key="k_t1",
        handoff=_handoff("conv_ttl_01", 1, 2),
    )
    assert r_c1.status == SessionLifecycleStatus.COMMITTED
    assert r_c1.state.version == 2
    assert r_c1.state.last_active_at == t1.isoformat()
    assert r_c1.state.expires_at == (t1 + timedelta(seconds=1800)).isoformat()

    # Step safely within sliding TTL up to 23h50m -> expires_at capped at created_at + 86400s
    cur = r_c1.state
    for step in range(1, 58):
        t_step = T0 + timedelta(seconds=1000 + step * 1500)
        if t_step >= T0 + timedelta(seconds=86400):
            break
        res_step = mgr.commit_turn(
            session_id="sess_ttl_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=_with_destination(cur, "Darjeeling", t_step.isoformat()),
            expected_version=cur.version,
            now=t_step,
        )
        cur = res_step.state
    assert cur.expires_at == (T0 + timedelta(seconds=86400)).isoformat()


# 11, 12, 13. Exact expiry boundary (now == expires_at) & rollover isolation
def test_expiry_boundary_rollover_and_no_revive() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_exp_01", conversation_id="conv_exp_01")
    cand = _with_destination(c.state, "Darjeeling", (T0 + timedelta(seconds=10)).isoformat())
    c2 = mgr.commit_turn(
        session_id="sess_exp_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=cand,
        expected_version=1,
        now=T0 + timedelta(seconds=10),
        idempotency_key="k_old",
        handoff=_handoff("conv_exp_01", 1, 2),
    )
    exp_dt = datetime.fromisoformat(c2.state.expires_at)

    # Exact boundary now == expires_at -> expired & rolled over to clean v1 session
    rolled = mgr.load_session(session_id="sess_exp_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=exp_dt)
    assert rolled.status == SessionLifecycleStatus.EXPIRED_ROLLED_OVER
    assert rolled.expired_state is not None
    assert rolled.expired_state.session_status == SessionStatus.EXPIRED
    assert rolled.state.version == 1
    assert rolled.state.session_status == SessionStatus.ACTIVE
    assert rolled.active_session_id != "sess_exp_01"
    assert rolled.state.slots == {} and rolled.state.current_intent is None and rolled.state.last_idempotency_key is None

    # Commit at/after expiry cannot revive old state
    c_new = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_exp_02", conversation_id="conv_exp_02")
    after_exp = T0 + timedelta(seconds=1801)
    revive = mgr.commit_turn(
        session_id="sess_exp_02",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c_new.state, "Shimla", after_exp.isoformat()),
        expected_version=1,
        now=after_exp,
    )
    assert revive.status == SessionLifecycleStatus.EXPIRED_ROLLED_OVER
    assert revive.state.slots == {}


# 14, 15. Atomic reset & stale reset conflict
def test_reset_clears_context_and_stale_reset_fails() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_rst_01", conversation_id="conv_rst_01")
    c2 = mgr.commit_turn(
        session_id="sess_rst_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c.state, "Darjeeling", (T0 + timedelta(seconds=10)).isoformat()),
        expected_version=1,
        now=T0 + timedelta(seconds=10),
        idempotency_key="k_pre_reset",
        handoff=_handoff("conv_rst_01", 1, 2),
    )

    # Stale reset at expected_version=1 must fail
    with pytest.raises(ConcurrencyConflictError):
        mgr.reset_session(
            session_id="sess_rst_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            expected_version=1,
            now=T0 + timedelta(seconds=20),
        )

    # Valid reset at expected_version=2 clears task & replay cache and returns clean ACTIVE v1
    rst = mgr.reset_session(
        session_id="sess_rst_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        expected_version=2,
        now=T0 + timedelta(seconds=20),
    )
    assert rst.status == SessionLifecycleStatus.RESET_COMPLETED
    assert rst.previous_state is not None
    assert rst.previous_state.session_status == SessionStatus.RESET
    assert rst.previous_state.slots == {} and rst.previous_state.current_intent is None
    assert rst.state.version == 1 and rst.state.session_status == SessionStatus.ACTIVE
    assert rst.active_session_id != "sess_rst_01"


# 16, 17, 18, 19. CAS conflict, real 2-thread barrier race, tampering & naive timestamp rejection
def test_cas_concurrency_barrier_race_and_tamper_rejection() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_cas_01", conversation_id="conv_cas_01")

    barrier = threading.Barrier(2)
    results: list[str] = []
    lock = threading.Lock()

    def _worker(dest: str) -> None:
        barrier.wait()
        try:
            res = mgr.commit_turn(
                session_id="sess_cas_01",
                owner_type=OwnerType.AUTHENTICATED_USER,
                owner_id="usr_1",
                candidate_state=_with_destination(c.state, dest, (T0 + timedelta(seconds=5)).isoformat()),
                expected_version=1,
                now=T0 + timedelta(seconds=5),
            )
            with lock:
                results.append(res.status.value)
        except ConcurrencyConflictError:
            with lock:
                results.append("CONFLICT")

    t1 = threading.Thread(target=_worker, args=("Darjeeling",))
    t2 = threading.Thread(target=_worker, args=("Shimla",))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    assert sorted(results) == ["COMMITTED", "CONFLICT"]
    final = mgr.load_session(session_id="sess_cas_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0 + timedelta(seconds=6))
    assert final.state.version == 2

    # Tampering owner_id or created_at rejected
    tampered = _with_destination(final.state, "Kolkata", (T0 + timedelta(seconds=10)).isoformat())
    tampered.owner_id = "usr_2"
    with pytest.raises(StateValidationError):
        mgr.commit_turn(
            session_id="sess_cas_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=tampered,
            expected_version=2,
            now=T0 + timedelta(seconds=10),
        )

    # Naive timestamp rejected
    with pytest.raises(StateValidationError):
        mgr.load_session(session_id="sess_cas_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=datetime(2027, 1, 1, 10, 0, 0))


# 20, 21, 22, 23, 24, 25. Idempotency replay, absent payload, key replacement, immutability
def test_idempotency_replay_no_payload_and_bounded_cache() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_idem_01", conversation_id="conv_idem_01")

    t1 = T0 + timedelta(seconds=10)
    h1 = _handoff("conv_idem_01", 1, 2, turn_id="turn_0001")
    h1_snapshot = deepcopy(h1.to_dict())
    res1 = mgr.commit_turn(
        session_id="sess_idem_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c.state, "Darjeeling", t1.isoformat()),
        expected_version=1,
        now=t1,
        idempotency_key="req_001",
        handoff=h1,
    )
    assert res1.status == SessionLifecycleStatus.COMMITTED
    assert h1.to_dict() == h1_snapshot

    # Duplicate key at +50s returns exact cached handoff without advancing version or sliding TTL
    replay = mgr.commit_turn(
        session_id="sess_idem_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c.state, "Shimla", (T0 + timedelta(seconds=50)).isoformat()),
        expected_version=1,
        now=T0 + timedelta(seconds=50),
        idempotency_key="req_001",
    )
    assert replay.status == SessionLifecycleStatus.IDEMPOTENT_REPLAY
    assert replay.state.version == 2
    assert replay.state.last_active_at == t1.isoformat()
    assert replay.replayed_handoff is not None
    assert replay.replayed_handoff.to_dict() == h1_snapshot
    validate_phase5_handoff(replay.replayed_handoff)

    # Unauthorized replay lookup rejected
    with pytest.raises(UnauthorizedSessionAccessError):
        mgr.commit_turn(
            session_id="sess_idem_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_other",
            candidate_state=_with_destination(c.state, "Shimla", (T0 + timedelta(seconds=50)).isoformat()),
            expected_version=1,
            now=T0 + timedelta(seconds=50),
            idempotency_key="req_001",
        )

    # New key committed WITHOUT handoff payload -> replay returns IDEMPOTENT_REPLAY_NO_PAYLOAD
    t2 = T0 + timedelta(seconds=60)
    res2 = mgr.commit_turn(
        session_id="sess_idem_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(res1.state, "Shimla", t2.isoformat()),
        expected_version=2,
        now=t2,
        idempotency_key="req_002",
        handoff=None,
    )
    assert res2.status == SessionLifecycleStatus.COMMITTED
    replay_no_payload = mgr.commit_turn(
        session_id="sess_idem_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(res1.state, "Shimla", (T0 + timedelta(seconds=70)).isoformat()),
        expected_version=2,
        now=T0 + timedelta(seconds=70),
        idempotency_key="req_002",
    )
    assert replay_no_payload.status == SessionLifecycleStatus.IDEMPOTENT_REPLAY_NO_PAYLOAD
    assert replay_no_payload.state.version == 3


# Issue 1: Unkeyed commit clears previous last_idempotency_key & cached_handoff (K1 can never replay H2)
def test_unkeyed_commit_clears_idempotency_key_and_cached_handoff() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_unkey_01", conversation_id="conv_unkey_01")

    t1 = T0 + timedelta(seconds=10)
    h1 = _handoff("conv_unkey_01", 1, 2, turn_id="turn_0001")
    r1 = mgr.commit_turn(
        session_id="sess_unkey_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c.state, "Darjeeling", t1.isoformat()),
        expected_version=1,
        now=t1,
        idempotency_key="K1",
        handoff=h1,
    )
    assert r1.state.last_idempotency_key == "K1"

    # Unkeyed commit (idempotency_key=None) cloned from r1.state (which still has K1)
    t2 = T0 + timedelta(seconds=20)
    h2 = _handoff("conv_unkey_01", 2, 3, turn_id="turn_0002")
    r2 = mgr.commit_turn(
        session_id="sess_unkey_01",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(r1.state, "Shimla", t2.isoformat()),
        expected_version=2,
        now=t2,
        idempotency_key=None,
        handoff=h2,
    )
    assert r2.status == SessionLifecycleStatus.COMMITTED
    assert r2.state.last_idempotency_key is None
    assert r2.replayed_handoff is None
    stored_after = store.get("sess_unkey_01", policy=SessionPolicyConfig())
    assert stored_after is not None and stored_after.cached_handoff is None

    # Retrying K1 with stale expected_version=2 must NOT replay H2; it must fail CAS conflict
    with pytest.raises(ConcurrencyConflictError):
        mgr.commit_turn(
            session_id="sess_unkey_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=_with_destination(r1.state, "Darjeeling", (T0 + timedelta(seconds=25)).isoformat()),
            expected_version=2,
            now=T0 + timedelta(seconds=25),
            idempotency_key="K1",
        )


# Issue 2: Atomic rollover & reset (duplicate replacement ID leaves old session untouched; competing rotation race)
def test_atomic_rotation_duplicate_id_fails_without_partial_mutation_and_concurrent_race() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    # Create an existing colliding session ID
    mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_2", now=T0, session_id="sess_taken_01", conversation_id="conv_taken_01")

    # 2A. Expired rollover with colliding replacement ID -> DuplicateSessionError, old session untouched
    c_exp = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_rot_exp", conversation_id="conv_rot_exp")
    with pytest.raises(DuplicateSessionError):
        mgr.load_session(
            session_id="sess_rot_exp",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            now=T0 + timedelta(seconds=1800),
            new_session_id="sess_taken_01",
            new_conversation_id="conv_new_01",
        )
    old_after_exp_fail = store.get("sess_rot_exp", policy=SessionPolicyConfig())
    assert old_after_exp_fail is not None
    assert old_after_exp_fail.state.session_status == SessionStatus.ACTIVE
    assert old_after_exp_fail.state.version == 1

    # 2B. Reset with colliding replacement ID -> DuplicateSessionError, old session untouched
    c_rst = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_rot_rst", conversation_id="conv_rot_rst")
    with pytest.raises(DuplicateSessionError):
        mgr.reset_session(
            session_id="sess_rot_rst",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            expected_version=1,
            now=T0 + timedelta(seconds=10),
            new_session_id="sess_taken_01",
            new_conversation_id="conv_new_02",
        )
    old_after_rst_fail = store.get("sess_rot_rst", policy=SessionPolicyConfig())
    assert old_after_rst_fail is not None
    assert old_after_rst_fail.state.session_status == SessionStatus.ACTIVE
    assert old_after_rst_fail.state.version == 1

    # 2F. Concurrent competing reset race from same expected_version=1: exactly 1 wins
    c_race = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_rot_race", conversation_id="conv_rot_race")
    barrier = threading.Barrier(2)
    outcomes: list[str] = []
    lock = threading.Lock()

    def _reset_worker(new_sid: str, new_cid: str) -> None:
        barrier.wait()
        try:
            res = mgr.reset_session(
                session_id="sess_rot_race",
                owner_type=OwnerType.AUTHENTICATED_USER,
                owner_id="usr_1",
                expected_version=1,
                now=T0 + timedelta(seconds=15),
                new_session_id=new_sid,
                new_conversation_id=new_cid,
            )
            with lock:
                outcomes.append(res.status.value)
        except Exception as exc:
            with lock:
                outcomes.append(type(exc).__name__)

    t1 = threading.Thread(target=_reset_worker, args=("sess_win_a", "conv_win_a"))
    t2 = threading.Thread(target=_reset_worker, args=("sess_win_b", "conv_win_b"))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    assert outcomes.count("RESET_COMPLETED") == 1
    assert len(outcomes) == 2


# Issue 3: InMemorySessionStore.compare_and_swap rejects mismatched session_id
def test_store_cas_rejects_mismatched_session_id() -> None:
    store = InMemorySessionStore()
    policy = SessionPolicyConfig()
    mgr = SessionManager(store, policy=policy)
    c1 = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_cas_key1", conversation_id="conv_cas_key1")
    c2 = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_cas_key2", conversation_id="conv_cas_key2")

    wrong_rec = StoredSessionRecord(state=c2.state, cached_handoff=None)
    with pytest.raises(StateValidationError, match="does not match"):
        store.compare_and_swap("sess_cas_key1", 1, wrong_rec, policy=policy)
    assert store.get("sess_cas_key1", policy=policy).state.session_id == "sess_cas_key1"


# Issue 4: commit_turn rejects terminal candidate statuses (RESET, CLOSED, EXPIRED)
@pytest.mark.parametrize("terminal_status", [SessionStatus.RESET, SessionStatus.CLOSED, SessionStatus.EXPIRED])
def test_commit_turn_rejects_terminal_candidate_statuses(terminal_status: SessionStatus) -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_term_01", conversation_id="conv_term_01")
    cand = _with_destination(c.state, "Darjeeling", (T0 + timedelta(seconds=10)).isoformat())
    cand.session_status = terminal_status
    with pytest.raises(StateValidationError, match="terminal state"):
        mgr.commit_turn(
            session_id="sess_term_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=cand,
            expected_version=1,
            now=T0 + timedelta(seconds=10),
        )
    still_active = mgr.load_session(session_id="sess_term_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0 + timedelta(seconds=11))
    assert still_active.state.session_status == SessionStatus.ACTIVE
    assert still_active.state.version == 1


# Issue 5: Runtime 24h absolute lifetime cap expires an actively kept-alive session at created_at + 86400s
def test_runtime_absolute_24h_cap_expires_actively_slid_session() -> None:
    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_24h_01", conversation_id="conv_24h_01")

    # Commit at 23h50m (sliding deadline would be 24h20m, capped to 24h00m)
    t_recent = T0 + timedelta(hours=23, minutes=50)
    # First keep session alive with intermediate commits every 25m
    cur = c.state
    for step in range(1, 58):
        t_step = T0 + timedelta(minutes=25 * step)
        if t_step > t_recent:
            break
        res = mgr.commit_turn(
            session_id="sess_24h_01",
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=_with_destination(cur, "Darjeeling", t_step.isoformat()),
            expected_version=cur.version,
            now=t_step,
            idempotency_key=f"k_{step}",
        )
        cur = res.state
    assert cur.expires_at == (T0 + timedelta(seconds=86400)).isoformat()

    # At exact 24h boundary (15m after last 23h45m commit, well inside 30m sliding window), session MUST expire
    t_24h = T0 + timedelta(seconds=86400)
    rolled = mgr.load_session(session_id="sess_24h_01", owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=t_24h)
    assert rolled.status == SessionLifecycleStatus.EXPIRED_ROLLED_OVER
    assert rolled.expired_state is not None
    assert rolled.expired_state.session_status == SessionStatus.EXPIRED
    assert rolled.state.session_status == SessionStatus.ACTIVE
    assert rolled.state.version == 1
    assert rolled.state.slots == {}
    assert rolled.state.last_idempotency_key is None


# Issue A: Expired session while AWAITING_CLARIFICATION clears pending_clarification & rotates cleanly
@pytest.mark.parametrize("entry_point", ["load_session", "commit_turn", "reset_session"])
def test_expiry_while_awaiting_clarification_rolls_over_cleanly(entry_point: str) -> None:
    from ml.src.conversation import ClarificationReason, ClarificationStatus, PendingClarification

    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        now=T0,
        session_id=f"sess_clr_{entry_point}",
        conversation_id=f"conv_clr_{entry_point}",
    )
    t1 = T0 + timedelta(seconds=10)
    cand = c.state.__class__.from_dict(deepcopy(c.state.to_dict()))
    cand.current_intent_id = "I05"
    cand.current_intent = "PACKING_ADVICE"
    cand.current_topic = "packing_trip"
    cand.session_status = SessionStatus.AWAITING_CLARIFICATION
    cand.unresolved_fields = ["destination"]
    cand.pending_clarification = PendingClarification(
        clarification_id="clr_001",
        field="destination",
        reason=ClarificationReason.MISSING_MANDATORY,
        candidates=[],
        status=ClarificationStatus.PENDING,
        asked_at=t1.isoformat(),
        attempts=1,
    )
    committed = mgr.commit_turn(
        session_id=c.active_session_id,
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=cand,
        expected_version=1,
        now=t1,
        idempotency_key="k_clr",
        handoff=_handoff(c.active_conversation_id, 1, 2),
    )
    exp_dt = datetime.fromisoformat(committed.state.expires_at)

    if entry_point == "load_session":
        res = mgr.load_session(
            session_id=c.active_session_id,
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            now=exp_dt,
        )
    elif entry_point == "commit_turn":
        res = mgr.commit_turn(
            session_id=c.active_session_id,
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            candidate_state=committed.state,
            expected_version=2,
            now=exp_dt,
        )
    else:
        res = mgr.reset_session(
            session_id=c.active_session_id,
            owner_type=OwnerType.AUTHENTICATED_USER,
            owner_id="usr_1",
            expected_version=2,
            now=exp_dt,
        )

    assert res.status == SessionLifecycleStatus.EXPIRED_ROLLED_OVER
    assert res.expired_state is not None
    assert res.expired_state.session_status == SessionStatus.EXPIRED
    assert res.expired_state.pending_clarification is None
    assert res.expired_state.last_idempotency_key is None
    validate_conversation_state(res.expired_state)
    old_rec = store.get(c.active_session_id, policy=SessionPolicyConfig())
    assert old_rec is not None and old_rec.cached_handoff is None

    assert res.state.session_status == SessionStatus.ACTIVE
    assert res.state.version == 1
    assert res.state.pending_clarification is None
    assert res.state.slots == {} and res.state.current_intent is None
    assert res.state.last_idempotency_key is None
    validate_conversation_state(res.state)


# Issue B: reset_session has no idempotency_key parameter and clears replay metadata
def test_reset_clears_last_idempotency_key_and_replay_cache() -> None:
    import inspect

    assert "idempotency_key" not in inspect.signature(SessionManager.reset_session).parameters

    store = InMemorySessionStore()
    mgr = SessionManager(store)
    c = mgr.create_session(
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        now=T0,
        session_id="sess_rst_key",
        conversation_id="conv_rst_key",
    )
    t1 = T0 + timedelta(seconds=5)
    mgr.commit_turn(
        session_id="sess_rst_key",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        candidate_state=_with_destination(c.state, "Darjeeling", t1.isoformat()),
        expected_version=1,
        now=t1,
        idempotency_key="k_before_reset",
        handoff=_handoff("conv_rst_key", 1, 2),
    )
    rst = mgr.reset_session(
        session_id="sess_rst_key",
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        expected_version=2,
        now=T0 + timedelta(seconds=10),
    )
    assert rst.status == SessionLifecycleStatus.RESET_COMPLETED
    assert rst.previous_state is not None
    assert rst.previous_state.last_idempotency_key is None
    old_rec = store.get("sess_rst_key", policy=SessionPolicyConfig())
    assert old_rec is not None
    assert old_rec.state.last_idempotency_key is None
    assert old_rec.cached_handoff is None
    assert rst.state.last_idempotency_key is None


# Issue C: Direct store rotate_session enforces owner match, terminal old status, and ACTIVE v1 replacement
def test_store_rotate_session_enforces_owner_and_status_safeguards() -> None:
    store = InMemorySessionStore()
    policy = SessionPolicyConfig()
    mgr = SessionManager(store, policy=policy)
    c1 = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_1", now=T0, session_id="sess_rot_c1", conversation_id="conv_rot_c1")
    c2 = mgr.create_session(owner_type=OwnerType.AUTHENTICATED_USER, owner_id="usr_2", now=T0, session_id="sess_rot_c2", conversation_id="conv_rot_c2")

    term_ok = c1.state.__class__.from_dict(deepcopy(c1.state.to_dict()))
    term_ok.session_status = SessionStatus.RESET
    term_ok.version = 2

    # 1. Cross-owner replacement rejected without mutating c1
    repl_wrong_owner = c2.state.__class__.from_dict(deepcopy(c2.state.to_dict()))
    repl_wrong_owner.session_id = "sess_rot_new1"
    repl_wrong_owner.conversation_id = "conv_rot_new1"
    with pytest.raises(UnauthorizedSessionAccessError):
        store.rotate_session(
            "sess_rot_c1",
            1,
            StoredSessionRecord(state=term_ok),
            StoredSessionRecord(state=repl_wrong_owner),
            policy=policy,
        )
    assert store.get("sess_rot_c1", policy=policy).state.session_status == SessionStatus.ACTIVE

    # 2. Non-terminal old record rejected without mutating c1
    with pytest.raises(StateValidationError, match="terminal old status"):
        store.rotate_session(
            "sess_rot_c1",
            1,
            StoredSessionRecord(state=c1.state),
            StoredSessionRecord(state=c1.state.__class__.from_dict(dict(c1.state.to_dict(), session_id="sess_rot_new2", conversation_id="conv_rot_new2"))),
            policy=policy,
        )
    assert store.get("sess_rot_c1", policy=policy).state.session_status == SessionStatus.ACTIVE


# Change A: Direct store rotate_session terminal-record identity, version, and replay-clear invariants
@pytest.mark.parametrize(
    ("mutation_kind", "exc_cls"),
    [
        ("owner_id", UnauthorizedSessionAccessError),
        ("owner_type", UnauthorizedSessionAccessError),
        ("conversation_id", StateValidationError),
        ("created_at", StateValidationError),
        ("wrong_version", StateValidationError),
        ("replay_key", StateValidationError),
        ("cached_handoff", StateValidationError),
    ],
)
def test_store_rotate_session_rejects_tampered_terminal_record_without_mutation(
    mutation_kind: str,
    exc_cls: type[Exception],
) -> None:
    store = InMemorySessionStore()
    policy = SessionPolicyConfig()
    mgr = SessionManager(store, policy=policy)
    c1 = mgr.create_session(
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        now=T0,
        session_id="sess_term_chk",
        conversation_id="conv_term_chk",
    )

    term = c1.state.__class__.from_dict(deepcopy(c1.state.to_dict()))
    term.session_status = SessionStatus.RESET
    term.version = 2
    term_handoff = None

    if mutation_kind == "owner_id":
        term.owner_id = "usr_tampered"
    elif mutation_kind == "owner_type":
        term.owner_type = OwnerType.ANONYMOUS_SESSION
    elif mutation_kind == "conversation_id":
        term.conversation_id = "conv_tampered"
    elif mutation_kind == "created_at":
        shifted = (T0 - timedelta(minutes=5)).isoformat()
        term.created_at = shifted
    elif mutation_kind == "wrong_version":
        term.version = 3
    elif mutation_kind == "replay_key":
        term.last_idempotency_key = "k_stale"
    elif mutation_kind == "cached_handoff":
        term_handoff = _handoff("conv_term_chk", 1, 2)

    repl = c1.state.__class__.from_dict(deepcopy(c1.state.to_dict()))
    repl.session_id = "sess_term_new"
    repl.conversation_id = "conv_term_new"

    with pytest.raises(exc_cls):
        store.rotate_session(
            "sess_term_chk",
            1,
            StoredSessionRecord(state=term, cached_handoff=term_handoff),
            StoredSessionRecord(state=repl, cached_handoff=None),
            policy=policy,
        )

    old_after = store.get("sess_term_chk", policy=policy)
    assert old_after is not None
    assert old_after.state.session_status == SessionStatus.ACTIVE
    assert old_after.state.version == 1
    assert old_after.state.owner_id == "usr_1"
    assert store.get("sess_term_new", policy=policy) is None


def test_store_rotate_session_valid_rotation_succeeds() -> None:
    store = InMemorySessionStore()
    policy = SessionPolicyConfig()
    mgr = SessionManager(store, policy=policy)
    c1 = mgr.create_session(
        owner_type=OwnerType.AUTHENTICATED_USER,
        owner_id="usr_1",
        now=T0,
        session_id="sess_rot_ok",
        conversation_id="conv_rot_ok",
    )
    term = c1.state.__class__.from_dict(deepcopy(c1.state.to_dict()))
    term.session_status = SessionStatus.EXPIRED
    term.version = 2
    repl = c1.state.__class__.from_dict(deepcopy(c1.state.to_dict()))
    repl.session_id = "sess_rot_ok_new"
    repl.conversation_id = "conv_rot_ok_new"

    old_rec, new_rec = store.rotate_session(
        "sess_rot_ok",
        1,
        StoredSessionRecord(state=term, cached_handoff=None),
        StoredSessionRecord(state=repl, cached_handoff=None),
        policy=policy,
    )
    assert old_rec.state.session_status == SessionStatus.EXPIRED
    assert old_rec.state.version == 2
    assert new_rec.state.session_status == SessionStatus.ACTIVE
    assert new_rec.state.version == 1
