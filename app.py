import streamlit as st
import numpy as np
import pickle
import os

# --- Load trained model safely ---
model_path = "gb_house_model.pkl"

if not os.path.exists(model_path):
    st.error(" Model file 'gb_house_model.pkl' not found in this folder")
    st.stop()

with open(model_path, "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="House Price Prediction", layout="centered")

st.title(" House Price Prediction App")
st.write("Enter house details to predict price")

# --- INPUT FIELDS ---
area = st.number_input("Area (sq ft)", min_value=0)
bedrooms = st.number_input("Number of Bedrooms", min_value=0)
bathrooms = st.number_input("Number of Bathrooms", min_value=0)
stories = st.number_input("Number of Floors", min_value=0)
parking = st.number_input("Parking Spaces", min_value=0)

# --- Categorical features ---
mainroad = st.selectbox("Main Road Access", ["Yes", "No"])
guestroom = st.selectbox("Guest Room", ["Yes", "No"])
basement = st.selectbox("Basement", ["Yes", "No"])

# --- Convert categorical to numeric ---
mainroad = 1 if mainroad == "Yes" else 0
guestroom = 1 if guestroom == "Yes" else 0
basement = 1 if basement == "Yes" else 0

# --- Create input array ---
input_data = np.array([[area, bedrooms, bathrooms, stories, parking, mainroad, guestroom]])

# --- Prediction ---
if st.button("Predict Price"):
    try:
        prediction = model.predict(input_data)
        st.success(f"💰 Estimated House Price: ₹ {prediction[0]:,.2f}")
    except Exception as e:
        st.error(f" Prediction error: {e}")