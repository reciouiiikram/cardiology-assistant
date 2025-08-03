import streamlit as st

# Add Custom CSS
def add_custom_css():
    st.markdown("""
    <style>
        body { background-color: #EAF2F8; color: #333; font-family: 'Arial', sans-serif; }
        .stButton > button {
            background-color: #2374AB; color: white; border: none;
            padding: 10px 20px; border-radius: 10px; font-size: 16px;
            transition: all 0.3s ease;
        }
        .stButton > button:hover { background-color: #195A85; transform: scale(1.05); }
        .main-title { text-align: center; font-size: 40px; font-weight: bold; color: #2374AB; }
        .cardiology-header { background-color: #2374AB; padding: 20px; border-radius: 8px; }
        .cardiology-header h1 { color: white; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

add_custom_css()

# Header
st.markdown('<div class="cardiology-header"><h1> ❤️Cardiology Assistant❤️</h1></div>', unsafe_allow_html=True)
st.markdown('<p class="main-title">Helping Doctors Make Better Decisions 🚑</p>', unsafe_allow_html=True)

st.sidebar.header("By RECIOUI Ikram")
st.sidebar.title("📖 How to Use This App")
st.sidebar.write("""
1. **🔍 Select a Symptom:** Choose the patient's symptom.
2. **🩺 View Diagnosis:** The app suggests a potential diagnosis.
3. **💊 Choose Treatments:** Select treatments for the patient.
4. **⚠️ Check Interactions:** Review dangerous drug interactions.
""")

# Symptoms & Diagnosis
symptoms_to_diagnosis = {
    "Chest pain": "Angina",
    "Shortness of breath": "Heart failure",
    "Fatigue": "Anemia",
    "Irregular heartbeat": "Arrhythmia",
    "Dizziness": "Hypotension",
    "Palpitations": "Atrial Fibrillation",
    "Edema": "Congestive heart failure",
    "Rapid heart rate": "Tachycardia",
    "Slow heart rate": "Bradycardia",
    "Swollen legs": "Peripheral artery disease",
    "Cough": "Left-sided heart failure",
    "Sore throat": "Infective endocarditis",
    "Bluish skin": "Cyanotic heart disease",
    "Cold extremities": "Shock",
    "Sweating": "Acute myocardial infarction",
    "Fainting": "Ventricular arrhythmia",
    "Weak pulse": "Severe aortic stenosis",
    "Chest tightness": "Myocardial infarction",
    "Fatigue and dizziness": "Cardiomyopathy",
    "Breathing difficulty": "Pulmonary embolism",
}

# Diagnosis & Treatments
diagnosis_to_treatments = {
    "Angina": ["Aspirin", "Nitroglycerin", "Beta-blockers", "Calcium channel blockers"],
    "Heart failure": ["ACE inhibitors", "Diuretics", "Beta-blockers", "ARBs"],
    "Anemia": ["Iron supplements", "Vitamin B12", "Erythropoietin"],
    "Arrhythmia": ["Anti-arrhythmic drugs", "Beta-blockers", "Pacemaker", "Ablation therapy"],
    "Hypotension": ["Fludrocortisone", "Midodrine", "Increased salt intake"],
    "Atrial Fibrillation": ["Anticoagulants", "Beta-blockers", "Amiodarone"],
    "Congestive heart failure": ["Diuretics", "ACE inhibitors", "Beta-blockers", "Aldosterone antagonists"],
    "Tachycardia": ["Beta-blockers", "Calcium channel blockers", "Ablation therapy"],
    "Bradycardia": ["Atropine", "Pacemaker", "Isoproterenol"],
    "Peripheral artery disease": ["Antiplatelet therapy", "Statins", "Exercise therapy"],
    "Left-sided heart failure": ["Diuretics", "ACE inhibitors", "Beta-blockers"],
    "Infective endocarditis": ["Antibiotics", "Surgery (in severe cases)"],
    "Cyanotic heart disease": ["Surgical repair", "Prostaglandins", "Oxygen therapy"],
    "Shock": ["Fluid resuscitation", "Vasopressors", "Inotropes"],
    "Acute myocardial infarction": ["Aspirin", "Thrombolytics", "Beta-blockers", "PCI (angioplasty)"],
    "Ventricular arrhythmia": ["Amiodarone", "Lidocaine", "Implantable cardioverter-defibrillator (ICD)"],
    "Severe aortic stenosis": ["Valve replacement", "Balloon valvuloplasty"],
    "Myocardial infarction": ["Aspirin", "Thrombolytics", "Beta-blockers", "PCI (angioplasty)"],
    "Cardiomyopathy": ["Beta-blockers", "ACE inhibitors", "Heart transplant"],
    "Pulmonary embolism": ["Anticoagulants", "Thrombolytics", "Inferior vena cava filter"],
}

# Treatment Details (FULL DETAILS NOW)
treatment_details = {
    "Aspirin": {
        "Dosage": "81-325 mg/day",
        "Contraindications": "Gastric ulcers, bleeding disorders, asthma",
        "Pediatric Dose": "Not recommended (Reye's syndrome risk)"
    },
    "Nitroglycerin": {
        "Dosage": "0.3-0.6 mg sublingually every 5 min (max 3 doses)",
        "Contraindications": "Severe hypotension, PDE5 inhibitor use",
        "Pediatric Dose": "Not commonly used in children"
    },
    "Beta-blockers": {
        "Dosage": "50-100 mg/day (varies by type)",
        "Contraindications": "Bradycardia, asthma, heart block",
        "Pediatric Dose": "0.5-2 mg/kg/day"
    },
    "Calcium channel blockers": {
        "Dosage": "30-120 mg/day (varies by type)",
        "Contraindications": "Severe hypotension, heart block",
        "Pediatric Dose": "0.1-0.3 mg/kg/day"
    },
    "ACE inhibitors": {
        "Dosage": "10-40 mg/day",
        "Contraindications": "Pregnancy, renal failure, hyperkalemia",
        "Pediatric Dose": "0.1-0.5 mg/kg/day"
    },
    "Diuretics": {
        "Dosage": "20-80 mg/day",
        "Contraindications": "Dehydration, electrolyte imbalance, kidney failure",
        "Pediatric Dose": "1-2 mg/kg/day"
    },
    "ARBs": {
        "Dosage": "40-80 mg/day",
        "Contraindications": "Pregnancy, renal failure, hyperkalemia",
        "Pediatric Dose": "0.1-0.5 mg/kg/day"
    },
    "Iron supplements": {
        "Dosage": "50-100 mg/day",
        "Contraindications": "Hemochromatosis, peptic ulcer disease",
        "Pediatric Dose": "3-6 mg/kg/day"
    },
    "Vitamin B12": {
        "Dosage": "1000 mcg IM monthly or 500 mcg oral daily",
        "Contraindications": "Allergy to cobalt or B12",
        "Pediatric Dose": "Varies (consult pediatrician)"
    },
    "Erythropoietin": {
        "Dosage": "50-100 U/kg IV 3x per week",
        "Contraindications": "Uncontrolled hypertension, cancer",
        "Pediatric Dose": "Weight-based dosing"
    },
    "Anti-arrhythmic drugs": {
        "Dosage": "Varies by drug (Amiodarone: 200-400 mg/day)",
        "Contraindications": "Heart block, lung/liver disease",
        "Pediatric Dose": "Weight-based dosing"
    },
    "Pacemaker": {
        "Dosage": "Surgical implantation required",
        "Contraindications": "None (used for severe bradycardia)",
        "Pediatric Dose": "Implantation varies by case"
    },
    "Anticoagulants": {
        "Dosage": "Varies by type (Warfarin: 2-5 mg/day)",
        "Contraindications": "Bleeding disorders, active bleeding",
        "Pediatric Dose": "Warfarin: 0.2-0.5 mg/kg/day"
    },
    "Amiodarone": {
        "Dosage": "200-400 mg/day",
        "Contraindications": "Thyroid disease, liver disease",
        "Pediatric Dose": "Weight-based dosing"
    },
    "Ablation therapy": {
        "Dosage": "Surgical procedure",
        "Contraindications": "Uncontrolled arrhythmias, pregnancy",
        "Pediatric Dose": "Procedure-based"
    },
}

# Drug Interactions
dangerous_combinations = [
    {"Drug A": "Aspirin", "Drug B": "Warfarin", "Risk": "⚠️ High bleeding risk"},
    {"Drug A": "ACE inhibitors", "Drug B": "Potassium supplements", "Risk": "⚠️ Hyperkalemia"},
    {"Drug A": "Beta-blockers", "Drug B": "Calcium channel blockers", "Risk": "⚠️ Low heart rate"},
    {"Drug A": "Thrombolytics", "Drug B": "NSAIDs", "Risk": "⚠️ Increased bleeding risk"},
    {"Drug A": "Diuretics", "Drug B": "Lithium", "Risk": "⚠️ Toxic lithium levels"},
]

# Symptom Selection
symptom = st.selectbox("🩺 Select a symptom:", ["Select symptom"] + list(symptoms_to_diagnosis.keys()))

# Suggest Diagnosis
if symptom != "Select symptom":
    diagnosis = symptoms_to_diagnosis[symptom]
    st.subheader(f"🔎 Suggested Diagnosis: **{diagnosis}**")
else:
    diagnosis = st.selectbox("Or select a diagnosis:", ["Select diagnosis"] + list(diagnosis_to_treatments.keys()))

# Suggest Treatments
if diagnosis != "Select diagnosis":
    st.subheader("💊 Suggested Treatments")
    treatments = diagnosis_to_treatments[diagnosis]
    selected_treatments = st.multiselect("Select treatments for the patient:", treatments)
else:
    selected_treatments = []

# Display Treatment Details
if selected_treatments:
    st.subheader("📋 Treatment Details")
    for treatment in selected_treatments:
        if treatment in treatment_details:
            details = treatment_details[treatment]
            st.markdown(f"""
            **🩺 {treatment}**  
            - 💊 **Dosage:** {details['Dosage']}  
            - ⚠️ **Contraindications:** {details['Contraindications']}  
            - 👶 **Pediatric Dose:** {details['Pediatric Dose']}  
            """, unsafe_allow_html=True)

# Drug Interaction Check
if selected_treatments:
    st.subheader("⚠️ Drug Interaction Check")
    interactions = []
    for treatment in selected_treatments:
        for combo in dangerous_combinations:
            if treatment.split(" ")[0] in combo.values():
                interactions.append(combo)

    if interactions:
        st.error("🚨 Dangerous Drug Interactions Detected!")
        for interaction in interactions:
            st.write(f"- {interaction['Drug A']} and {interaction['Drug B']}: {interaction['Risk']}")
    else:
        st.success("✅ No dangerous drug interactions detected.")
