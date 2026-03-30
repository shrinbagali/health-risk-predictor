import streamlit as st
import pickle
import pandas as pd
import numpy as np
import base64

# ================= VIDEO FUNCTION =================
@st.cache_data
def get_video():
    with open("background.mp4", "rb") as f:
        return base64.b64encode(f.read()).decode()

video_base64 = get_video()

# ================= BACKGROUND VIDEO =================
def set_video_bg():
    st.markdown(f"""
    <style>
    .stApp {{
        background: transparent;
    }}

    .video-container {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: -1;
        overflow: hidden;
    }}

    .video-container video {{
        min-width: 100%;
        min-height: 100%;
        object-fit: cover;
        opacity: 0.35;
    }}

    .overlay {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.6);
        z-index: -1;
    }}
    </style>

    <div class="video-container">
        <video autoplay muted loop>
            <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
        </video>
    </div>

    <div class="overlay"></div>
    """, unsafe_allow_html=True)

# ================= SESSION =================
if "started" not in st.session_state:
    st.session_state.started = False

# APPLY VIDEO BG EVERYWHERE
set_video_bg()

# ================= INTRO =================
if not st.session_state.started:

    st.markdown("<h1 style='text-align:center;color:white;'>🧠 AI Health Risk Predictor</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;color:white;'>Smart Healthcare using AI</h3>", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("🚀 Enter Application"):
        st.session_state.started = True
        st.rerun()

    st.stop()

# ================= MAIN APP =================

st.set_page_config(page_title="AI Health Predictor", layout="wide")

# LOAD MODEL
model = pickle.load(open("model.pkl", "rb"))

# HEADER
st.markdown("<h1 style='text-align:center;color:white;'>🧠 AI Health Risk Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:white;'>Built by <b>Shrin S Bagali</b> | CSE (AIML)</p>", unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns(2)

# INPUT
with col1:
    st.subheader("📋 Enter Health Details")

    preg = st.number_input("Pregnancies", 0, 20)
    glucose = st.number_input("Glucose", 0, 200)
    bp = st.number_input("Blood Pressure", 0, 150)
    skin = st.number_input("Skin Thickness", 0, 100)
    insulin = st.number_input("Insulin", 0, 900)
    bmi = st.number_input("BMI", 0.0, 50.0)
    dpf = st.number_input("DPF", 0.0, 2.5)
    age = st.number_input("Age", 1, 120)

    predict_btn = st.button("🚀 Predict")

# VISUAL
with col2:
    st.subheader("📊 Health Overview")

    chart_data = pd.DataFrame({
        "Parameter": ["Glucose", "BP", "BMI", "Age"],
        "Value": [glucose, bp, bmi, age]
    })

    st.bar_chart(chart_data.set_index("Parameter"))

st.markdown("---")

# PREDICTION
if predict_btn:
    input_df = pd.DataFrame([[preg, glucose, bp, skin, insulin, bmi, dpf, age]],
    columns=['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age'])

    prediction = model.predict(input_df)
    risk = int((glucose + bmi + age) / 3)

    if prediction[0] == 1:
        st.error("🔴 High Risk")
        st.progress(min(risk, 100))
    else:
        st.success("🟢 Low Risk")
        st.progress(min(risk//2, 100))

# SUGGESTIONS
st.subheader("🤖 Smart Suggestions")

if glucose > 140:
    st.warning("⚠️ Reduce sugar intake")
if bmi > 30:
    st.warning("⚠️ Maintain healthy weight")
if bp > 130:
    st.warning("⚠️ Monitor BP")

if glucose <= 140 and bmi <= 30 and bp <= 130:
    st.success("✅ All parameters look normal")

# CHATBOT
st.markdown("---")
st.subheader("💬 AI Chatbot")

msg = st.text_input("Ask about health...")

def chatbot(text):
    text = text.lower()
    if "diabetes" in text:
        return "Diabetes is high blood sugar condition."
    elif "diet" in text:
        return "Eat balanced diet and avoid sugar."
    elif "exercise" in text:
        return "Exercise daily for 30 mins."
    else:
        return "Ask about diabetes, diet, exercise 😊"

if msg:
    st.write("🤖", chatbot(msg))

# FOOTER
st.markdown("<p style='text-align:center;color:white;'>🚀 Final Project | Shrin S Bagali</p>", unsafe_allow_html=True)