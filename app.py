print("APP.PY LOADED")

import streamlit as st
from waste_data import waste_categories
from gemini_helper import classify_unknown_item

# Page Configuration
st.set_page_config(
    page_title="AI Waste Segregation Assistant",
    page_icon="♻️",
    layout="centered"
)

# Title
st.title("♻️ AI Waste Segregation Assistant")

# SDG Information
st.info("""
🌍 Supported Sustainable Development Goals

• SDG 11 - Sustainable Cities and Communities
• SDG 12 - Responsible Consumption and Production
• SDG 13 - Climate Action
""")

# Waste Item Input
item = st.text_input("Enter Waste Item")

# Image Upload
uploaded_file = st.file_uploader(
    "Upload Waste Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    st.image(
        uploaded_file,
        caption="Uploaded Image",
        use_container_width=True
    )

# Classification Button
if st.button("Classify Waste"):

    item = item.lower().strip()

    if item in waste_categories:

        result = waste_categories[item]

        st.success("✅ Classification Complete")

        st.metric(
            "Waste Category",
            result["category"]
        )

        st.metric(
            "Recyclable",
            result["recyclable"]
        )

        st.success(
            f"Recommendation: {result['recommendation']}"
        )

    else:

        st.info("🤖 Item not found in database. Using AI...")

        try:

            ai_result = classify_unknown_item(item)

            st.success("AI Classification Complete")
            st.write(ai_result)

        except Exception as e:

            st.error(f"Error: {e}")