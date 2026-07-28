import streamlit as st
from backend.predictor import predict
from utils.constants import *

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Prediction")

st.write("Enter the patient's medical information below.")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input("Age", 18, 100)

    sex = st.selectbox("Gender", list(SEX.keys()))

    cp = st.selectbox("Chest Pain Type", list(CHEST_PAIN.keys()))

    trestbps = st.number_input("Resting Blood Pressure")

    chol = st.number_input("Cholesterol")

    fbs = st.selectbox(
        "Fasting Blood Sugar >120 mg/dl",
        list(FASTING_BS.keys())
    )

    restecg = st.selectbox(
        "Rest ECG",
        list(REST_ECG.keys())
    )

with col2:

    thalach = st.number_input("Maximum Heart Rate")

    exang = st.selectbox(
        "Exercise Induced Angina",
        list(EXERCISE_ANGINA.keys())
    )

    oldpeak = st.number_input(
        "Old Peak",
        step=0.1
    )

    slope = st.selectbox(
        "ST Slope",
        list(ST_SLOPE.keys())
    )

    ca = st.slider(
        "Major Vessels",
        0,
        4
    )

    thal = st.selectbox(
        "Thalassemia",
        [0,1,2,3]
    )

if st.button("Predict"):

    sample = {

        "age": age,
        "sex": SEX[sex],
        "cp": CHEST_PAIN[cp],
        "trestbps": trestbps,
        "chol": chol,
        "fbs": FASTING_BS[fbs],
        "restecg": REST_ECG[restecg],
        "thalach": thalach,
        "exang": EXERCISE_ANGINA[exang],
        "oldpeak": oldpeak,
        "slope": ST_SLOPE[slope],
        "ca": ca,
        "thal": thal

    }

    prediction, probability = predict(sample)

    if prediction == 1:

        st.error("⚠️ High Risk of Heart Disease")

    else:

        st.success("✅ No Heart Disease Detected")

    st.metric(
        "Confidence",
        f"{probability*100:.2f}%"
    )