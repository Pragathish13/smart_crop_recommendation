import streamlit as st
import pandas as pd
import joblib
from utils import recommend_fertilizer, get_crop_profit_data

st.set_page_config(page_title="Smart Crop Recommender")

st.title("🌱 Smart Crop Recommendation System")
st.markdown("Enter your soil values below:")

# Inputs
N = st.number_input("Nitrogen (N)", 0, 200, 90)
P = st.number_input("Phosphorus (P)", 0, 200, 40)
K = st.number_input("Potassium (K)", 0, 200, 40)
ph = st.number_input("pH", 0.0, 14.0, 6.5)
temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
humidity = st.number_input("Humidity (%)", 0.0, 100.0, 80.0)
rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 200.0)

if st.button("🔍 Predict"):
    model = joblib.load("crop_model.pkl")
    data = [[N, P, K, temperature, humidity, ph, rainfall]]
    predicted_crop = model.predict(data)[0]

    st.success(f"✅ Recommended Crop: **{predicted_crop}**")
    
    # Fertilizer suggestion
    fert = recommend_fertilizer(N, P, K, ph)
    st.info(f"💊 Fertilizer Suggestion: {fert}")
    
    # Economic analysis
    econ = get_crop_profit_data(predicted_crop)
    st.markdown("### 💰 Crop Economics")
    st.markdown(f"""
    - **Season**: {econ['season']} ({'✅ Suitable' if econ['season_valid'] else '❌ Not Ideal'})
    - **Market Price**: ₹{econ['market_price']} per kg
    - **Cost per Acre**: ₹{econ['cost']}
    - **Expected Yield**: {econ['yield']} kg/acre
    - **Expected Income**: ₹{econ['income']}
    - **Estimated Profit**: ₹{econ['profit']} ({econ['profit_status']})
    """)

