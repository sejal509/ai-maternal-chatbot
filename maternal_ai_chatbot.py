import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Maternal AI Assistant", layout="centered")

# ------------------------------
# SESSION STATE
# ------------------------------
if "stage" not in st.session_state:
    st.session_state.stage = "language"
if "name" not in st.session_state:
    st.session_state.name = ""
if "language" not in st.session_state:
    st.session_state.language = "English"

# ------------------------------
# TITLE
# ------------------------------
st.title("🤰 Maternal AI Health Chatbot")
st.markdown("Your friendly pregnancy support assistant 💚")

# ------------------------------
# LANGUAGE SELECTION
# ------------------------------
if st.session_state.stage == "language":
    st.subheader("🌍 Choose Language / भाषा चुनें")
    lang = st.radio("", ["English", "Hindi"])
    if st.button("Continue"):
        st.session_state.language = lang
        st.session_state.stage = "intro"
        st.rerun()

# ------------------------------
# INTRO + NAME
# ------------------------------
elif st.session_state.stage == "intro":
    st.subheader("Hello beautiful soul 🌸")
    name = st.text_input("What should I call you?")
    if st.button("Next"):
        if name:
            st.session_state.name = name
            st.session_state.stage = "details"
            st.rerun()

# ------------------------------
# BASIC DETAILS
# ------------------------------
elif st.session_state.stage == "details":
    st.subheader(f"Nice to meet you, {st.session_state.name} 💚")

    age = st.number_input("Your Age", 15, 50)
    weight = st.number_input("Your Weight (kg)", 30.0, 150.0)
    week = st.number_input("Pregnancy Week", 1, 42)
    doctor_visit = st.radio("Have you consulted a doctor recently?", ["Yes", "No"])

    if st.button("Continue to Symptoms"):
        st.session_state.age = age
        st.session_state.weight = weight
        st.session_state.week = week
        st.session_state.doctor = doctor_visit
        st.session_state.stage = "symptoms"
        st.rerun()

# ------------------------------
# SYMPTOMS
# ------------------------------
elif st.session_state.stage == "symptoms":

    st.subheader("Tell me your symptoms 💬")

    symptoms = {
        "Severe headache": 2,
        "Blurred vision": 2,
        "Swelling in hands/face": 2,
        "High fever": 2,
        "Bleeding": 3,
        "Abdominal pain": 2,
        "Dizziness": 1,
        "Vomiting": 1,
        "Chest pain": 3,
        "Shortness of breath": 3,
        "Decreased baby movement": 3,
        "Back pain": 1,
        "Fatigue": 1,
        "Nausea": 1,
        "High blood pressure history": 3
    }

    selected = st.multiselect("Select symptoms you are experiencing:", list(symptoms.keys()))

    if st.button("Analyze"):
        score = sum([symptoms[s] for s in selected])
        st.session_state.score = score
        st.session_state.selected = selected
        st.session_state.stage = "result"
        st.rerun()

# ------------------------------
# RESULT
# ------------------------------
elif st.session_state.stage == "result":

    score = st.session_state.score
    week = st.session_state.week

    # Trimester
    if week <= 12:
        trimester = "First Trimester"
    elif week <= 27:
        trimester = "Second Trimester"
    else:
        trimester = "Third Trimester"

    st.subheader(f"Health Analysis for {st.session_state.name} 💚")
    st.write(f"Trimester: {trimester}")
    st.write(f"Risk Score: {score}")

    # Risk Logic
    if score <= 3:
        risk = "Low Risk"
        message = "Your symptoms indicate low risk. Continue healthy habits and regular checkups."
    elif score <= 6:
        risk = "Moderate Risk"
        message = "Some symptoms require monitoring. Please consult a doctor soon."
    else:
        risk = "High Risk"
        message = "⚠️ High risk detected. Please seek medical care immediately."

    st.subheader(f"Risk Level: {risk}")
    st.write(message)

    # Doctor logic
    if st.session_state.doctor == "No" and score >= 4:
        st.warning("You should consult a doctor as soon as possible.")
    elif st.session_state.doctor == "Yes":
        st.success("Good! Continue following your doctor's advice.")

    # Emergency
    if score >= 7 or "Bleeding" in st.session_state.selected:
        st.error("🚨 Emergency Alert! Visit nearest hospital immediately.")
        st.write("📞 Maternal Helpline: 102")

    # Advice bank (50 chatbot-style responses)
    advice_list = [
        "Stay hydrated 💧",
        "Take adequate rest 🛌",
        "Avoid stress 🌿",
        "Eat iron-rich foods 🥬",
        "Attend regular checkups 🏥",
        "Monitor baby movements 👶",
        "Avoid heavy lifting 🚫",
        "Take prenatal vitamins 💊",
        "Sleep on left side 🌙",
        "Keep emergency contacts ready 📱",
        "Report unusual pain immediately ⚠️",
        "Check blood pressure regularly 🩺",
        "Maintain balanced diet 🥗",
        "Do light walking 🚶‍♀️",
        "Avoid junk food 🍔",
        "Limit caffeine ☕",
        "Track weight weekly ⚖️",
        "Practice breathing exercises 🌬️",
        "Keep stress low 💆‍♀️",
        "Avoid smoking areas 🚭",
        "Stay emotionally supported ❤️",
        "Watch swelling carefully 👀",
        "Consult doctor if fever persists 🌡️",
        "Don’t ignore severe headache 🚨",
        "Keep hydrated in summer ☀️",
        "Have regular ultrasounds 🖥️",
        "Keep medical reports organized 📂",
        "Ensure proper sleep 😴",
        "Maintain hygiene 🧼",
        "Eat protein-rich foods 🍳",
        "Practice gentle stretching 🧘‍♀️",
        "Avoid self-medication ❌",
        "Monitor sugar levels 🍬",
        "Stay positive ✨",
        "Seek help if anxious 💚",
        "Talk openly with doctor 🗣️",
        "Keep family informed 👪",
        "Rest if dizzy 💫",
        "Avoid sudden movements 🚶",
        "Keep emergency kit ready 🎒",
        "Stay calm during discomfort 🌸",
        "Avoid crowded areas 🚷",
        "Wear comfortable clothes 👗",
        "Monitor baby's kicks daily 👣",
        "Eat fruits daily 🍎",
        "Drink milk regularly 🥛",
        "Avoid heavy exercise 🏋️",
        "Stay informed 📚",
        "Listen to your body 💞",
        "You’re doing amazing 🌼"
    ]

    st.markdown("### Personalized Advice 💬")
    for tip in advice_list[:5]:
        st.write("•", tip)

    # REPORT DOWNLOAD
    report_data = {
        "Name": st.session_state.name,
        "Age": st.session_state.age,
        "Weight": st.session_state.weight,
        "Week": st.session_state.week,
        "Risk Score": score,
        "Risk Level": risk,
        "Date": datetime.now()
    }

    df = pd.DataFrame([report_data])
    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Health Report",
        data=csv,
        file_name="maternal_health_report.csv",
        mime="text/csv"
    )

    st.markdown("### Final Message 💚")
    st.write("This AI tool does not replace medical advice.")
    st.write("If symptoms worsen, seek immediate medical attention.")
    st.write("Take care of yourself and your little one 🤰✨")