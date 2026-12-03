import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Iris Predictor", page_icon="🌼")
st.header("Iris Flower Prediction")
st.caption("Move the sliders to set the measurements (cm)")

sepal_length = st.slider("Sepal length", 4.0, 8.0, 5.8, 0.1)
sepal_width = st.slider("Sepal width", 2.0, 4.5, 3.0, 0.1)
petal_length = st.slider("Petal length", 1.0, 7.0, 4.3, 0.1)
petal_width = st.slider("Petal width", 0.1, 2.5, 1.3, 0.1)

if st.button("Predict species"):
    features = [sepal_length, sepal_width, petal_length, petal_width]
    try:
        res = requests.post(f"{API_URL}/predict", json={"feature_array": features}, timeout=10)
        res.raise_for_status()
        species = res.json()["prediction"]["class_name"]
        st.success(f"The flower is: {species.title()}")
    except requests.RequestException as err:
        st.error(f"API request failed: {err}")
