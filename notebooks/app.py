import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Forest Cover Predictor", page_icon="🌲", layout="centered")

@st.cache_resource
def load_assets():
    model = joblib.load('../models/best_model.pkl')
    scaler = joblib.load('../models/final_scaler.pkl')
    cols_to_keep = joblib.load('../models/cols_to_keep.pkl')
    le = joblib.load('../models/label_encoder.pkl')
    return model, scaler, cols_to_keep, le

try:
    model, scaler, cols_to_keep, le = load_assets()
except Exception as e:
    st.error(f"Failed to load models. Make sure you have run the preceding cells to save them. Error: {e}")
    st.stop()

st.title("🌲 Forest Cover Type Predictor")
st.markdown("Enter the forest characteristics below to predict the dominant cover type.")

st.header("Input Features")
input_data = {}

cols = st.columns(3)
for i, col_name in enumerate(cols_to_keep):
    with cols[i % 3]:
        input_data[col_name] = st.number_input(f"{col_name}", value=0.0)

if st.button("Predict Cover Type", type="primary"):
    try:
        # Create a DataFrame for the selected features
        input_df = pd.DataFrame([input_data])

        # Scale the features
        input_scaled = scaler.transform(input_df)

        # Make Prediction
        prediction = model.predict(input_scaled)

        # Inverse transform to get the actual class name
        class_name = le.inverse_transform(prediction)[0]

        st.success(f"**Predicted Cover Type:** {class_name}")
        st.balloons()
    except Exception as e:
        st.error(f"Error during prediction: {e}")
