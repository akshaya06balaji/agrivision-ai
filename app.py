import streamlit as st
from models.crop_recommendation import show_crop_recommendation
from models.fertilizer_recommendation import show_fertilizer_recommendation
from models.yield_prediction import show_yield_prediction
from models.weather import show_weather

st.set_page_config(page_title="AgriVision AI", page_icon="🌱")

st.markdown("""
<div style="background:linear-gradient(90deg,#1B8A3A,#8BC34A,#FFC107);
padding:30px;border-radius:18px;text-align:center">
<h1 style="color:white;margin:0">🌾 AgriVision AI</h1>
<p style="color:white;font-size:20px;margin:0">Smart Farming, Better Harvest 🚜</p>
</div>
""", unsafe_allow_html=True)

menu = st.sidebar.selectbox(
    "Select Module",
    ["Home", "Crop Recommendation", "Fertilizer Recommendation", "Yield Prediction", "Weather"],
)

if menu == "Home":
    st.subheader("Smart Agriculture Prediction System")
    cards = [
        ("🌱", "Crop", "Ready", "#C8E6C9"),
        ("🧪", "Fertilizer", "Ready", "#FFE0B2"),
        ("📈", "Yield", "Ready", "#BBDEFB"),
        ("🌦️", "Weather", "Ready", "#B3E5FC"),
    ]
    for col, (icon, name, status, color) in zip(st.columns(4), cards):
        col.markdown(f"""
<div style="background:{color};padding:20px;border-radius:15px;text-align:center;height:230px">
<div style="font-size:48px;line-height:70px">{icon}</div><div style="font-size:24px;font-weight:700;line-height:50px">{name}</div><div style="line-height:30px">{status}</div>
</div>
""", unsafe_allow_html=True)

elif menu == "Crop Recommendation":
    show_crop_recommendation()

elif menu == "Fertilizer Recommendation":
    show_fertilizer_recommendation()

elif menu == "Yield Prediction":
    show_yield_prediction()

elif menu == "Weather":
    show_weather()