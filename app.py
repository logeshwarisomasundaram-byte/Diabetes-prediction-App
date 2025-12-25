import streamlit as st
import joblib
import numpy as np
model = joblib.load("diabetes_final_model.pkl")
st.title("🩺Diabetes Predictor page")
st.write("Enter the details below to see the result")

# Input details
pregnancies = st.number_input("Number of Pregnancies",0,10,1)
glucose = st.number_input("Glucose",0,300,100)
bp = st.number_input("Blood Presure",0,200,70)
skin = st.number_input("Skin Thickness",0,100,20)
insulin = st.number_input("Insulin level", 0,900,80)
bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
pedigree = st.number_input("Diabetes Pedigree Function", 0.0,3.0, 0.5)
age = st.number_input("Age", 0, 120, 30)

# Prediction button
if st.button("Show the result"):
    features = np.array([[pregnancies,glucose, bp, skin, insulin, bmi, pedigree, age]])
    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("Prediction:There is a possibility of diabetes;medical consultation is advised.")
    else:
        st.success("Prediction:You are non-diabetic and perfectly healthy.")