"""Create and audit a corrected 120-query Phase 3 evaluation dataset."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
ORIGINAL_QUERY_PATH = PHASE3_DIR / "candidate_queries.jsonl"
CORRECTED_QUERY_PATH = PHASE3_DIR / "candidate_queries_corrected.jsonl"
AUDIT_PATH = PHASE3_DIR / "query_dataset_repair_audit.json"
REPAIR_REPORT_PATH = PHASE3_DIR / "query_dataset_repair_report.md"


SCENARIOS = [
    ("I03", "HEAT_RISK", "STATIC", "How can travelers reduce heat-related illness during outdoor activities?", "यात्री बाहरी गतिविधियों के दौरान गर्मी से होने वाली बीमारी कैसे कम कर सकते हैं?", "Travelers outdoor activities mein heat illness se bachne ke liye kya karein?", "EN", "HI", "HINGLISH"),
    ("I03", "HEAT_RISK", "STATIC", "What signs suggest a traveler may need urgent care for heat illness?", "गर्मी से बीमारी में कब तुरंत डॉक्टर या आपातकालीन मदद चाहिए?", "Heat illness ke symptoms severe hon to kab urgent care lena chahiye?", "EN", "HI", "HINGLISH"),
    ("I03", "HEAT_RISK", "STATIC", "What heat precautions should older travelers discuss before a trip?", "बुज़ुर्ग यात्री यात्रा से पहले गर्मी से बचाव के लिए क्या सलाह लें?", "Older travelers ko trip se pehle heat precautions kya discuss karni chahiye?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What general safety steps apply before an adventure trip?", "साहसिक यात्रा से पहले सामान्य सुरक्षा कदम क्या हैं?", "Adventure trip se pehle general safety steps kya hain?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What should hikers consider about terrain, weather and emergency planning?", "पैदल यात्रियों को भूभाग, मौसम और आपात योजना के बारे में क्या सोचना चाहिए?", "Hikers ko terrain, weather aur emergency planning mein kya check karna chahiye?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "How should travelers prepare for cold exposure during a mountain trip?", "पहाड़ी यात्रा में ठंड से बचाव के लिए यात्री कैसे तैयारी करें?", "Mountain trip mein cold exposure se bachne ke liye kya prepare karna chahiye?", "EN", "HI", "HINGLISH"),
    ("I05", "PACKING_ADVICE", "STATIC", "What basic items belong in a personal travel health kit?", "व्यक्तिगत यात्रा स्वास्थ्य किट में कौन सी बुनियादी चीज़ें रखनी चाहिए?", "Personal travel health kit mein basic items kya hone chahiye?", "EN", "HI", "HINGLISH"),
    ("I05", "PACKING_ADVICE", "STATIC", "What should a travel kit include for a remote-area trip?", "दूरदराज़ क्षेत्र की यात्रा के लिए किट में क्या होना चाहिए?", "Remote area trip ke liye travel kit mein kya pack karna chahiye?", "EN", "HI", "HINGLISH"),
    ("I05", "PACKING_ADVICE", "STATIC", "How should travelers personalize a health kit for a trip?", "यात्री अपनी यात्रा के अनुसार स्वास्थ्य किट कैसे अनुकूलित करें?", "Trip ke according travel health kit ko kaise personalize karein?", "EN", "HI", "HINGLISH"),
    ("I07", "DESTINATION_DISCOVERY", "STATIC", "What official travel-health topics should I review before choosing a destination?", "किसी जगह को चुनने से पहले कौन से आधिकारिक यात्रा-स्वास्थ्य विषय देखें?", "Destination choose karne se pehle official travel-health topics kya review karun?", "EN", "HI", "HINGLISH"),
    ("I07", "DESTINATION_DISCOVERY", "STATIC", "What general health considerations apply to high-altitude destinations?", "ऊँचाई वाले स्थानों के लिए सामान्य स्वास्थ्य विचार क्या हैं?", "High-altitude destinations ke liye general health considerations kya hain?", "EN", "HI", "HINGLISH"),
    ("I07", "DESTINATION_DISCOVERY", "STATIC", "What should travelers know before visiting remote adventure destinations?", "दूरदराज़ साहसिक गंतव्य जाने से पहले यात्रियों को क्या जानना चाहिए?", "Remote adventure destination visit karne se pehle kya jaana chahiye?", "EN", "HI", "HINGLISH"),
    ("I06", "ACTIVITY_SUGGESTION", "STATIC", "What outdoor activities require extra heat precautions?", "किन बाहरी गतिविधियों में अतिरिक्त गर्मी से सावधानी चाहिए?", "Kaunsi outdoor activities mein extra heat precautions zaroori hain?", "EN", "HI", "HINGLISH"),
    ("I06", "ACTIVITY_SUGGESTION", "STATIC", "How can travelers adapt hiking plans to reduce altitude risk?", "ऊँचाई के जोखिम को कम करने के लिए यात्री पैदल यात्रा की योजना कैसे बदलें?", "Altitude risk kam karne ke liye hiking plans kaise adjust karein?", "EN", "HI", "HINGLISH"),
    ("I06", "ACTIVITY_SUGGESTION", "STATIC", "What precautions apply to outdoor travel in strong sun?", "तेज़ धूप में बाहरी यात्रा के लिए कौन सी सावधानियाँ हैं?", "Strong sun mein outdoor travel ke liye precautions kya hain?", "EN", "HI", "HINGLISH"),
    ("I01", "CURRENT_WEATHER", "LIVE", "What is the current temperature in Delhi?", "दिल्ली का अभी तापमान कितना है?", "Delhi ka abhi temperature kya hai?", "EN", "HI", "HINGLISH"),
    ("I01", "CURRENT_WEATHER", "LIVE", "Is there severe weather where I am right now?", "क्या मेरे वर्तमान स्थान पर गंभीर मौसम है?", "Mere current location par severe weather hai kya?", "EN", "HI", "HINGLISH"),
    ("I02", "WEATHER_FORECAST", "LIVE", "What is the weather forecast for Mumbai tomorrow?", "कल मुंबई के लिए मौसम पूर्वानुमान क्या है?", "Kal Mumbai ka weather forecast kya hai?", "EN", "HI", "HINGLISH"),
    ("I02", "WEATHER_FORECAST", "LIVE", "Will it rain in Goa this weekend?", "क्या इस सप्ताहांत गोवा में बारिश होगी?", "Is weekend Goa mein rain hogi kya?", "EN", "HI", "HINGLISH"),
    ("I04", "TRAVEL_WEATHER", "LIVE", "What weather should I expect during my trip to Shimla next week?", "अगले हफ़्ते शिमला की यात्रा के दौरान कैसा मौसम रहेगा?", "Next week Shimla trip ke dauran weather kaisa rahega?", "EN", "HI", "HINGLISH"),
    ("I04", "TRAVEL_WEATHER", "LIVE", "Can you check live conditions along my route to Manali?", "क्या आप मनाली के मेरे रास्ते की लाइव स्थिति देख सकते हैं?", "Manali route ki live conditions check karoge?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "LIVE", "Are there any active flood alerts for my location?", "क्या मेरे स्थान के लिए कोई सक्रिय बाढ़ चेतावनी है?", "Mere location ke liye koi active flood alert hai?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "LIVE", "Is there a cyclone warning for the coast today?", "आज तट के लिए कोई चक्रवात चेतावनी है?", "Aaj coast ke liye cyclone warning hai kya?", "EN", "HI", "HINGLISH"),
    ("I09", "FOLLOW_UP", "LIVE", "What about the weather there tomorrow?", "वहाँ कल मौसम कैसा रहेगा?", "Wahan kal weather kaisa rahega?", "EN", "HI", "HINGLISH"),
    ("I10", "CLARIFICATION", "LIVE", "I meant Friday, not Saturday.", "मेरा मतलब शुक्रवार से है, शनिवार से नहीं।", "Mera matlab Friday hai, Saturday nahi.", "EN", "HI", "HINGLISH"),
    ("I11", "OUT_OF_SCOPE", "STATIC", "Can you explain how a search engine ranks websites?", "सर्च इंजन वेबसाइटों को कैसे रैंक करता है?", "Search engine websites ko rank kaise karta hai?", "EN", "HI", "HINGLISH"),
    ("I12", "UNKNOWN", "STATIC", "I think the other thing maybe.", "मुझे लगता है दूसरी चीज़ शायद।", "Mujhe lagta hai woh dusri wali maybe.", "EN", "HI", "HINGLISH"),
    ("I01", "CURRENT_WEATHER", "STATIC", "What does weather refer to in general travel guidance?", "सामान्य यात्रा मार्गदर्शन में मौसम का क्या मतलब है?", "General travel guidance mein weather ka kya matlab hai?", "EN", "HI", "HINGLISH"),
    ("I05", "PACKING_ADVICE", "STATIC", "What should I pack for sun protection during a tropical trip?", "ट्रॉपिकल यात्रा में धूप से बचाव के लिए मुझे क्या पैक करना चाहिए?", "Tropical trip mein sun protection ke liye kya pack karun?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "How can travelers reduce UV exposure outdoors?", "यात्री बाहर पराबैंगनी विकिरण के जोखिम को कैसे कम करें?", "Travelers outdoor UV exposure ko kaise reduce karein?", "EN", "HI", "HINGLISH"),
    ("I03", "HEAT_RISK", "STATIC", "Which environmental factors increase heat risk while hiking?", "पैदल यात्रा में कौन से पर्यावरणीय कारक गर्मी के जोखिम बढ़ाते हैं?", "Hiking mein kaunse environmental factors heat risk badhate hain?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What emergency supplies are commonly recommended for a basic kit?", "बुनियादी किट के लिए सामान्य आपातकालीन सामान क्या सुझाए जाते हैं?", "Basic emergency kit mein commonly recommended supplies kya hain?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What pre-trip consultation topics help travelers assess health risks?", "पूर्व-यात्रा सलाह में कौन से विषय स्वास्थ्य जोखिम समझने में मदद करते हैं?", "Pre-trip consultation mein kaunse topics health risk assess karne mein help karte hain?", "EN", "HI", "HINGLISH"),
    ("I07", "DESTINATION_DISCOVERY", "STATIC", "What health information should travelers review for a high-altitude destination?", "ऊँचाई वाले गंतव्य के लिए यात्री कौन सी स्वास्थ्य जानकारी देखें?", "High-altitude destination ke liye travel health info kya review karni chahiye?", "EN", "HI", "HINGLISH"),
    ("I06", "ACTIVITY_SUGGESTION", "STATIC", "How can a traveler plan safer outdoor activity in hot conditions?", "गरम परिस्थितियों में यात्री सुरक्षित बाहरी गतिविधि कैसे योजना करे?", "Hot conditions mein traveler safer outdoor activity kaise plan kare?", "EN", "HI", "HINGLISH"),
    ("I04", "TRAVEL_WEATHER", "STATIC", "What general weather-related preparation applies before an international trip?", "अंतरराष्ट्रीय यात्रा से पहले सामान्य मौसम-संबंधी तैयारी क्या है?", "International trip se pehle general weather-related preparation kya hai?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What basic food and water precautions reduce illness while traveling?", "यात्रा के दौरान बीमारी कम करने के लिए बुनियादी खाद्य और जल सावधानियाँ क्या हैं?", "Travel mein illness reduce karne ke liye basic food aur water precautions kya hain?", "EN", "HI", "HINGLISH"),
    ("I08", "SAFETY_INFORMATION", "STATIC", "What should travelers do if they feel symptoms of altitude illness?", "ऊँचाई की बीमारी के लक्षण हों तो यात्रियों को क्या करना चाहिए?", "Altitude illness ke symptoms feel hon to travelers kya karein?", "EN", "HI", "HINGLISH"),
    ("I05", "PACKING_ADVICE", "STATIC", "What clothing and equipment help with sun and heat exposure?", "धूप और गर्मी के जोखिम में कौन से कपड़े और उपकरण मदद करते हैं?", "Sun aur heat exposure mein kaunse clothes aur equipment helpful hain?", "EN", "HI", "HINGLISH"),
    ("I04", "TRAVEL_WEATHER", "STATIC", "What general weather-related preparation applies to an adventure itinerary?", "साहसिक यात्रा कार्यक्रम के लिए सामान्य मौसम-संबंधी तैयारी क्या है?", "Adventure itinerary ke liye general weather-related preparation kya hai?", "EN", "HI", "HINGLISH"),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize(text: str) -> str:
    return " ".join(text.casefold().split())


def audit_original() -> dict[str, Any]:
    rows = [json.loads(line) for line in ORIGINAL_QUERY_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    exact_groups: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        exact_groups[normalize(row["text_original"])].append(row["query_id"])
    exact_duplicates = [ids for ids in exact_groups.values() if len(ids) > 1]
    template_groups: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        text = normalize(row["text_original"])
        text = text.replace("united states", "{place}").replace("brazil", "{place}")
        text = text.replace("जापान", "{place}").replace("भारत", "{place}")
        template_groups[text].append(row["query_id"])
    semantic_duplicates = [ids for ids in template_groups.values() if len(ids) > 1]
    return {
        "source_hash": sha256(ORIGINAL_QUERY_PATH),
        "row_count": len(rows),
        "distinct_exact_text_count": len(exact_groups),
        "exact_duplicate_group_count": len(exact_duplicates),
        "exact_duplicate_groups": exact_duplicates,
        "semantic_duplicate_group_count": len(semantic_duplicates),
        "semantic_duplicate_groups": semantic_duplicates,
    }


def build_corrected_dataset() -> dict[str, Any]:
    rows = []
    for index, scenario in enumerate(SCENARIOS, start=1):
        intent_id, intent_label, query_type, en, hi, hinglish, *_ = scenario
        for language, text in (("EN", en), ("HI", hi), ("HINGLISH", hinglish)):
            rows.append(
                {
                    "query_id": f"P3Q-CORR-{index:03d}-{language}",
                    "scenario_id": f"P3S-{index:03d}",
                    "text_original": text,
                    "language": language,
                    "intent_id": intent_id,
                    "intent_label": intent_label,
                    "query_type": query_type,
                    "domain": "HEALTH" if intent_label in {"HEAT_RISK", "SAFETY_INFORMATION"} else "GENERAL",
                    "jurisdiction": "GLOBAL",
                    "source_type": "LLM_GENERATED_UNREVIEWED",
                    "review_status": "UNREVIEWED",
                    "annotation_method": "PENDING",
                    "candidate_only": True,
                }
            )
    CORRECTED_QUERY_PATH.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )
    audit = audit_original()
    audit["corrected_dataset_hash"] = sha256(CORRECTED_QUERY_PATH)
    audit["corrected_row_count"] = len(rows)
    audit["corrected_language_counts"] = dict(sorted(Counter(row["language"] for row in rows).items()))
    audit["corrected_scenario_count"] = len(SCENARIOS)
    audit["corrected_intent_counts"] = dict(sorted(Counter(row["intent_id"] for row in rows).items()))
    audit["corrected_live_query_count"] = sum(row["query_type"] == "LIVE" for row in rows)
    audit["corrected_static_query_count"] = sum(row["query_type"] == "STATIC" for row in rows)
    audit["corrected_unique_query_text_count"] = len({normalize(row["text_original"]) for row in rows})
    audit["corrected_unique_query_id_count"] = len({row["query_id"] for row in rows})
    AUDIT_PATH.write_text(json.dumps(audit, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    return audit


if __name__ == "__main__":
    print(json.dumps(build_corrected_dataset(), ensure_ascii=False, indent=2))
