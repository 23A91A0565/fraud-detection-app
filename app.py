import streamlit as st
import pickle
import pandas as pd

# Load model
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Credit Card Fraud Detection")

st.write("Enter transaction details:")

input_data = []

for i in range(30):  # 30 features
    value = st.number_input(f"Feature {i+1}", value=0.0)
    input_data.append(value)

if st.button("Predict"):
    input_df = pd.DataFrame([input_data])
    
    prediction = model.predict(input_df)
    probability = model.predict_proba(input_df)[0][1]
    
    st.write(f"Fraud Probability: {probability:.4f}")
    
    if prediction[0] == 1:
        st.error("⚠ Fraud Transaction")
    else:
        st.success("✅ Normal Transaction")