import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.joblib")

st.title("🌸 Iris Flower Classification")
st.write("Enter flower measurements to predict its species.")

sepal_length = st.number_input(
    "Sepal Length (cm)",
    min_value=0.0
)

sepal_width = st.number_input(
    "Sepal Width (cm)",
    min_value=0.0
)

petal_length = st.number_input(
    "Petal Length (cm)",
    min_value=0.0
)

petal_width = st.number_input(
    "Petal Width (cm)",
    min_value=0.0
)

if st.button("Predict Species"):

    input_data = pd.DataFrame([
        [
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]
    ], columns=[
        "SepalLengthCm",
        "SepalWidthCm",
        "PetalLengthCm",
        "PetalWidthCm"
    ])

    prediction = model.predict(input_data)

    st.success(f"Predicted Species: {prediction[0]}")