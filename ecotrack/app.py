
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="EcoTrack | Sustainability Intelligence",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EcoTrack")
st.subheader("Global Sustainability Intelligence Platform")

st.markdown(
    "Explore environmental indicators and understand "
    "the challenges facing our planet."
)

st.info(
    "This initial version uses illustrative example data. "
    "It does not represent live global measurements."
)

# Sidebar
st.sidebar.title("🌱 EcoTrack Navigation")
page = st.sidebar.radio(
    "Choose a module",
    [
        "Global Overview",
        "Climate Monitor",
        "Air Quality",
        "Carbon Footprint",
        "About"
    ]
)

if page == "Global Overview":

    st.header("Environmental Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Climate indicator", "Illustrative")
    col2.metric("Air quality index", "Illustrative")
    col3.metric("Carbon emissions", "Illustrative")

    st.subheader("Example Environmental Data")

    data = pd.DataFrame({
        "Year": [2020, 2021, 2022, 2023, 2024],
        "Temperature anomaly (°C)": [
            0.8, 0.9, 1.0, 1.1, 1.2
        ]
    })

    fig = px.line(
        data,
        x="Year",
        y="Temperature anomaly (°C)",
        markers=True,
        title="Illustrative Temperature Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "Climate Monitor":

    st.header("🌡️ Climate Monitor")

    st.write(
        "Explore an example dataset of temperature anomalies."
    )

    climate = pd.DataFrame({
        "Year": [2020, 2021, 2022, 2023, 2024],
        "Anomaly": [0.8, 0.9, 1.0, 1.1, 1.2]
    })

    fig = px.bar(
        climate,
        x="Year",
        y="Anomaly",
        title="Illustrative Climate Data"
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "Air Quality":

    st.header("💨 Air Quality Monitor")

    st.write(
        "This module will eventually connect to real "
        "air-quality monitoring APIs."
    )

    city = st.text_input("Enter a city", "Bengaluru")

    st.write("Selected location:", city)
    st.warning(
        "Live pollution measurements are not connected yet."
    )

elif page == "Carbon Footprint":

    st.header("♻️ Personal Carbon Footprint")

    st.write(
        "Enter your activity and an emission factor "
        "to estimate associated emissions."
    )

    activity = st.number_input(
        "Activity amount (e.g. electricity in kWh)",
        min_value=0.0,
        value=0.0
    )

    factor = st.number_input(
        "Emission factor (kg CO₂e per activity unit)",
        min_value=0.0,
        value=0.0
    )

    if st.button("Calculate emissions"):
        result = activity * factor
        st.metric(
            "Estimated emissions",
            f"{result:.2f} kg CO₂e"
        )

elif page == "About":

    st.header("About EcoTrack")

    st.write("""
    EcoTrack is an open-source environmental intelligence
    platform designed to make sustainability information
    easier to explore and understand.

    Planned developments:

    - Global climate data integration
    - Air quality monitoring
    - Carbon footprint analysis
    - Water sustainability
    - Waste management
    - Environmental data visualization
    """)

st.sidebar.markdown("---")
st.sidebar.caption("EcoTrack | Open-source project")
