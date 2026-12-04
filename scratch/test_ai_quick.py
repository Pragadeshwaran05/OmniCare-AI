import os, sys, io
sys.path.insert(0, os.path.abspath('.'))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from dotenv import load_dotenv
load_dotenv()

from services.doctor_ai_assistant import ask_doctor_ai

patient_data = {
    "id": "a8360a17-d8a0-4524-bcc2-b1b4775e5c4f",
    "full_name": "Pragadeshwaran R",
    "health_id": "OMC-P5C4F"
}

timeline_events = [
    {
        "event_date": "2026-10-02",
        "event_type": "consultation",
        "diagnosis": "Acute Bronchitis with Mild Allergic Rhinitis",
        "medications": [
            {"name": "Tab. Augmentin 625 mg", "dose": "1 Tablet", "frequency": "Twice Daily"}
        ],
        "investigations": []
    }
]

print("--- Testing question: diagnoses ---")
ans1 = ask_doctor_ai("What are the patient's recent diagnoses?", timeline_events=timeline_events, patient_data=patient_data)
print("Answer 1:\n", ans1)

print("\n--- Testing empty patient ---")
ans_empty = ask_doctor_ai("What are the diagnoses?", timeline_events=[], patient_data={"full_name": "Empty Patient"})
print("Empty answer:\n", ans_empty)
