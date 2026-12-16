
import streamlit as st
import pandas as pd
import joblib
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "bike_demand_model.pkl"

MODEL_URL = "https://github.com/vempadapuharshini-del/Seoul-Bike-Sharing-Demand-Prediction/releases/download/v1.0.0/bike_demand_model.pkl"

if not MODEL_PATH.exists():
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)

model = joblib.load(MODEL_PATH)

st.set_page_config(
    page_title="Bike Demand Predictor",
    page_icon="🚲",
    layout="centered"
)

st.title("🚲 Urban Bike-Sharing Demand Predictor")

st.write(
    "Predict hourly bicycle rental demand using weather "
    "and calendar conditions."
)

st.subheader("Enter the conditions")

col1, col2 = st.columns(2)

with col1:
    hour = st.slider("Hour of the day", 0, 23, 8)
    temperature = st.number_input(
        "Temperature (°C)", -17.8, 39.4, 20.0
    )
    humidity = st.slider("Humidity (%)", 0, 100, 50)
    wind_speed = st.number_input(
        "Wind speed", 0.0, 7.4, 1.5
    )
    visibility = st.number_input(
        "Visibility", 27, 2000, 1500
    )
    dew_point = st.number_input(
        "Dew point temperature (°C)", -30.6, 27.2, 10.0
    )
    solar_radiation = st.number_input(
        "Solar Radiation", 0.0, 3.52, 0.5
    )

with col2:
    rainfall = st.number_input(
        "Rainfall", 0.0, 35.0, 0.0
    )
    snowfall = st.number_input(
        "Snowfall", 0.0, 8.8, 0.0
    )
    season = st.selectbox(
        "Season", ["Spring", "Summer", "Autumn", "Winter"]
    )
    holiday = st.selectbox(
        "Holiday", ["No Holiday", "Holiday"]
    )
    month = st.selectbox(
        "Month", list(range(1, 13)), index=5
    )
    day_of_week = st.selectbox(
        "Day of week (0=Monday, 6=Sunday)",
        list(range(7))
    )

is_weekend = int(day_of_week >= 5)

input_data = pd.DataFrame([{
    "Hour": hour,
    "Temperature": temperature,
    "Humidity": humidity,
    "Wind speed": wind_speed,
    "Visibility": visibility,
    "Dew point temperature": dew_point,
    "Solar Radiation": solar_radiation,
    "Rainfall": rainfall,
    "Snowfall": snowfall,
    "Seasons": season,
    "Holiday": holiday,
    "Month": month,
    "Day of Week": day_of_week,
    "Is Weekend": is_weekend
}])

if st.button("Predict Bike Demand"):
    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated hourly bike rentals: {max(0, round(prediction))}"
    )

    st.caption(
        "This is a model estimate, not a guaranteed rental count."
    )
