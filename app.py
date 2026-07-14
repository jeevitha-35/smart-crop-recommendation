# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
from datetime import datetime

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="🌾 Smart Crop Recommendation Agent",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Smart Crop Recommendation Agent")
st.write("AI Powered Crop Recommendation System")

# ==========================================
# LOAD MODEL
# ==========================================

try:
    model = joblib.load("crop_recommendation_model.pkl")
    label_encoder = joblib.load("label_encoder.pkl")
except Exception as e:
    st.error(f"Model Loading Error : {e}")
    st.stop()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Farmer Input")

N = st.sidebar.number_input(
    "Nitrogen (N)",
    min_value=0,
    max_value=150,
    value=90
)

P = st.sidebar.number_input(
    "Phosphorus (P)",
    min_value=0,
    max_value=150,
    value=40
)

K = st.sidebar.number_input(
    "Potassium (K)",
    min_value=0,
    max_value=250,
    value=40
)

temperature = st.sidebar.number_input(
    "Temperature (°C)",
    value=25.0
)

humidity = st.sidebar.number_input(
    "Humidity (%)",
    value=70.0
)

ph = st.sidebar.number_input(
    "Soil pH",
    value=6.5
)

rainfall = st.sidebar.number_input(
    "Rainfall (mm)",
    value=100.0
)

# ==========================================
# INPUT DATA
# ==========================================

input_data = pd.DataFrame({
    "N":[N],
    "P":[P],
    "K":[K],
    "temperature":[temperature],
    "humidity":[humidity],
    "ph":[ph],
    "rainfall":[rainfall]
})

st.subheader("📋 Input Values")
st.dataframe(input_data)

# ==========================================
# PREDICTION
# ==========================================

if st.button("🌱 Predict Crop"):

    prediction = model.predict(input_data)

    crop = label_encoder.inverse_transform(prediction)

    crop_name = crop[0].lower()

    st.success(f"🌾 Recommended Crop : {crop[0].title()}")

    # Confidence Score

    if hasattr(model, "predict_proba"):

        probability = model.predict_proba(input_data)

        confidence = probability.max()*100

        st.metric(
            "Prediction Confidence",
            f"{confidence:.2f}%"
        )
            # ==========================================
    # CROP INFORMATION
    # ==========================================

    crop_info = {

        "rice": {
            "season":"Kharif (June-July)",
            "fertilizer":"Urea, DAP, MOP",
            "irrigation":"Maintain 2-5 cm standing water during vegetative growth.",
            "disease":"Blast, Brown Spot, Bacterial Leaf Blight",
            "precautions":[
                "Use certified seeds.",
                "Avoid excessive nitrogen.",
                "Maintain proper drainage.",
                "Monitor pest attack every week.",
                "Spray fungicides only when disease symptoms appear."
            ],
            "yield":"4-6 tonnes/hectare"
        },

        "maize":{
            "season":"Kharif & Rabi",
            "fertilizer":"Urea, DAP, Potash",
            "irrigation":"Irrigate every 7-10 days.",
            "disease":"Leaf Blight, Rust",
            "precautions":[
                "Use hybrid certified seeds.",
                "Maintain proper spacing.",
                "Avoid waterlogging.",
                "Control weeds.",
                "Monitor stem borer attack."
            ],
            "yield":"5-8 tonnes/hectare"
        },

        "cotton":{
            "season":"Kharif",
            "fertilizer":"Urea, SSP, MOP",
            "irrigation":"Irrigate every 10-15 days.",
            "disease":"Leaf Curl Virus, Wilt",
            "precautions":[
                "Use resistant hybrids.",
                "Install pheromone traps.",
                "Avoid over irrigation.",
                "Monitor bollworm attack.",
                "Remove infected plants."
            ],
            "yield":"2-3 tonnes/hectare"
        },

        "banana":{
            "season":"Throughout the year",
            "fertilizer":"Organic Compost + Urea + Potash",
            "irrigation":"Drip irrigation recommended.",
            "disease":"Panama Wilt, Sigatoka",
            "precautions":[
                "Use disease free suckers.",
                "Avoid water stagnation.",
                "Apply mulch.",
                "Maintain spacing.",
                "Inspect leaves regularly."
            ],
            "yield":"30-40 tonnes/hectare"
        },

        "mango":{
            "season":"June-July",
            "fertilizer":"Farmyard Manure + NPK",
            "irrigation":"Weekly irrigation for young trees.",
            "disease":"Anthracnose, Powdery Mildew",
            "precautions":[
                "Prune infected branches.",
                "Spray fungicides if recommended.",
                "Keep orchard clean.",
                "Avoid overcrowding.",
                "Use healthy grafts."
            ],
            "yield":"8-10 tonnes/hectare"
        }

    }

    # ==========================================
    # SMART FARMING ADVISORY
    # ==========================================

    if crop_name in crop_info:

        info = crop_info[crop_name]

        st.markdown("---")

        st.header("🌱 Smart Farming Advisory")

        st.subheader("📅 Suitable Season")
        st.success(info["season"])

        st.subheader("🧪 Recommended Fertilizers")
        st.info(info["fertilizer"])

        st.subheader("💧 Irrigation")
        st.info(info["irrigation"])

        st.subheader("🦠 Common Diseases")
        st.warning(info["disease"])

        st.subheader("🛡️ Precautions")

        for item in info["precautions"]:
            st.write("✅", item)

        st.subheader("🌾 Expected Yield")
        st.success(info["yield"])

    else:

        st.warning("No advisory available for this crop.")
            # ==========================================
    # SOIL & WEATHER ANALYSIS
    # ==========================================

    st.markdown("---")
    st.header("🔍 Soil & Weather Analysis")

    # Soil pH
    st.subheader("🌱 Soil pH Analysis")

    if ph < 5.5:
        st.warning("⚠️ Soil is acidic.")
        st.write("Recommendation:")
        st.write("• Apply agricultural lime.")
        st.write("• Grow acid-tolerant crops if necessary.")

    elif ph > 7.5:
        st.warning("⚠️ Soil is alkaline.")
        st.write("Recommendation:")
        st.write("• Apply gypsum if recommended.")
        st.write("• Add organic compost regularly.")

    else:
        st.success("✅ Soil pH is suitable for most crops.")

    # Temperature
    st.subheader("🌡 Temperature Analysis")

    if temperature < 15:
        st.warning("Temperature is low. Crop growth may slow down.")

    elif temperature > 35:
        st.warning("High temperature detected. Increase irrigation frequency.")

    else:
        st.success("Temperature is suitable for healthy crop growth.")

    # Humidity
    st.subheader("💧 Humidity Analysis")

    if humidity < 40:
        st.warning("Low humidity may stress crops.")

    elif humidity > 85:
        st.warning("High humidity may increase fungal diseases.")

    else:
        st.success("Humidity level is good.")

    # Rainfall
    st.subheader("🌧 Rainfall Analysis")

    if rainfall < 50:
        st.warning("Low rainfall. Irrigation is recommended.")

    elif rainfall > 250:
        st.warning("Heavy rainfall expected. Ensure proper drainage.")

    else:
        st.success("Rainfall is adequate.")

    # Nitrogen
    st.subheader("🧪 Nitrogen (N)")

    if N < 50:
        st.warning("Nitrogen is low.")
        st.write("Recommendation: Apply Urea or organic manure.")

    elif N > 120:
        st.warning("Nitrogen is high.")
        st.write("Avoid excess nitrogen fertilizer.")

    else:
        st.success("Nitrogen level is balanced.")

    # Phosphorus
    st.subheader("🧪 Phosphorus (P)")

    if P < 30:
        st.warning("Phosphorus is low.")
        st.write("Recommendation: Apply DAP or SSP.")

    elif P > 90:
        st.warning("Phosphorus is high.")
        st.write("Avoid unnecessary phosphorus fertilizers.")

    else:
        st.success("Phosphorus level is balanced.")

    # Potassium
    st.subheader("🧪 Potassium (K)")

    if K < 30:
        st.warning("Potassium is low.")
        st.write("Recommendation: Apply MOP (Potash).")

    elif K > 120:
        st.warning("Potassium is high.")
        st.write("Avoid excess potash application.")

    else:
        st.success("Potassium level is balanced.")

    # ==========================================
    # FINAL FARMER ADVISORY
    # ==========================================

    st.markdown("---")
    st.header("👨‍🌾 General Farmer Advisory")

    st.info("""
✅ Conduct a soil test before every cropping season.

✅ Use certified quality seeds.

✅ Apply fertilizers according to soil test reports.

✅ Avoid excessive pesticide usage.

✅ Practice crop rotation.

✅ Remove diseased plants immediately.

✅ Monitor pest attacks every week.

✅ Use drip irrigation whenever possible.

✅ Avoid waterlogging.

✅ Follow government agricultural recommendations.

✅ Maintain proper drainage during heavy rainfall.

✅ Store harvested produce in dry, ventilated places.
""")
    # ==========================================
    # LOCATION DETAILS
    # ==========================================

    st.markdown("---")
    st.header("📍 Farm Location Details")

    state = st.selectbox(
        "Select State",
        [
            "Andhra Pradesh",
            "Telangana",
            "Tamil Nadu",
            "Karnataka",
            "Kerala",
            "Maharashtra",
            "Punjab",
            "Haryana",
            "Uttar Pradesh",
            "Madhya Pradesh",
            "Other"
        ]
    )

    district = st.text_input("District")

    soil_type = st.selectbox(
        "Soil Type",
        [
            "Alluvial",
            "Black",
            "Red",
            "Laterite",
            "Desert",
            "Mountain",
            "Saline",
            "Peaty"
        ]
    )

    st.success(f"📍 Location : {district}, {state}")

    # ==========================================
    # SOIL TYPE RECOMMENDATIONS
    # ==========================================

    st.markdown("---")
    st.header("🌍 Soil Type Recommendations")

    soil_data = {

        "Alluvial":"Suitable for Rice, Wheat, Sugarcane, Maize",

        "Black":"Suitable for Cotton, Soybean, Groundnut",

        "Red":"Suitable for Millets, Groundnut, Pulses",

        "Laterite":"Suitable for Tea, Coffee, Cashew",

        "Desert":"Suitable for Bajra and Guar",

        "Mountain":"Suitable for Apple, Potato, Tea",

        "Saline":"Salt tolerant crops recommended",

        "Peaty":"Suitable for Paddy and Jute"

    }

    st.info(soil_data[soil_type])

    # ==========================================
    # FERTILIZER RECOMMENDATION
    # ==========================================

    st.markdown("---")
    st.header("🧪 Fertilizer Recommendation")

    if N < 50:

        st.warning("Nitrogen Deficiency")
        st.write("Recommended : Urea")

    if P < 30:

        st.warning("Phosphorus Deficiency")
        st.write("Recommended : DAP / SSP")

    if K < 30:

        st.warning("Potassium Deficiency")
        st.write("Recommended : MOP (Potash)")

    if N >= 50 and P >= 30 and K >= 30:

        st.success("Current nutrient levels are acceptable.")

    # ==========================================
    # IRRIGATION SUGGESTION
    # ==========================================

    st.markdown("---")
    st.header("💧 Irrigation Suggestion")

    if rainfall < 60:

        st.warning("Rainfall is low.")
        st.write("Increase irrigation frequency.")

    elif rainfall > 200:

        st.warning("Heavy rainfall expected.")
        st.write("Avoid over-irrigation and ensure proper drainage.")

    else:

        st.success("Normal irrigation schedule is sufficient.")

    # ==========================================
    # AI RISK ANALYSIS
    # ==========================================

    st.markdown("---")
    st.header("🤖 AI Crop Risk Analysis")

    risk = []

    if humidity > 85:
        risk.append("High humidity may increase fungal diseases.")

    if temperature > 35:
        risk.append("High temperature may reduce crop yield.")

    if ph < 5.5:
        risk.append("Acidic soil may reduce nutrient availability.")

    if rainfall > 250:
        risk.append("Heavy rainfall may cause waterlogging.")

    if rainfall < 40:
        risk.append("Water stress is possible due to low rainfall.")

    if len(risk)==0:

        st.success("No major agricultural risks detected.")

    else:

        for r in risk:
            st.warning(r)

    # ==========================================
    # FARMER CHECKLIST
    # ==========================================

    st.markdown("---")
    st.header("✅ Before Sowing Checklist")

    checklist = [

        "Soil Test Completed",

        "Certified Seeds Purchased",

        "Proper Irrigation Available",

        "Fertilizers Ready",

        "Weather Checked",

        "Drainage Available",

        "Pesticides Available if Required"

    ]

    for item in checklist:

        st.checkbox(item)

    # ==========================================
    # FOOTER
    # ==========================================

    st.markdown("---")

    st.success("🌾 Smart Crop Recommendation Agent Completed Successfully")