# app.py
# Streamlit front-end for Planora – AI Travel Agent
# LLM-style UI & interactive visualizations

import streamlit as st
from agent import run_agent
import pandas as pd
import plotly.express as px
from streamlit_lottie import st_lottie
import requests

# Page config
st.set_page_config(page_title="Planora – AI Travel Agent", page_icon="🌍", layout="wide")

# Lottie animation loader
def load_lottie(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

st.title("🌍 Planora – AI Travel Agent")
st.subheader("Cognitive reasoning • Constraint-aware planning • Fast inference")

# Input
st.markdown("**Ask your travel question 👇**")
col1, col2, col3, col4 = st.columns(4)

with col1:
    source = st.text_input("Source City", "Chennai")
with col2:
    destination = st.text_input("Destination City", "Bangalore")
with col3:
    budget = st.number_input("Total Budget (₹)", min_value=100, value=5000, step=50)
with col4:
    duration = st.number_input("Duration (days)", min_value=1, value=3, step=1)

# Generate plan button
if st.button("Generate Travel Plan"):
    with st.spinner("Calculating optimized trip..."):
        result = run_agent(source, destination, budget, duration)

    if "error" in result:
        st.error(result["error"])
    else:
        st.success("✨ Travel plan generated successfully!")

        # Trip overview
        st.markdown("### 📌 Trip Overview")
        st.write(f"📍 **Destination:** {result['destination']}")
        st.write(f"🗓 **Duration:** {result['duration']} days")
        st.write(f"💰 **Per Day Budget:** ₹{result['per_day_budget']}")
        st.write(f"🏨 **Accommodation Options:** {', '.join(result['stay'])}")
        st.write(f"🍽 **Food Options:** {', '.join(result['food'])}")
        st.write(f"🚆 **Transport Strategy:** {result['transport']}")

        # Day-wise itinerary
        st.markdown("### 🗺 Day-wise Trip Flow")
        for idx, day in enumerate(result["itinerary"], 1):
            st.markdown(f"**Day {idx}**")
            st.write(day["morning"])
            st.write(day["afternoon"])
            st.write(day["evening"])

        # Budget allocation chart
        st.markdown("### 💸 Budget Allocation")
        budget_df = pd.DataFrame(list(result["budget_allocation"].items()), columns=["Category", "Amount"])
        fig = px.pie(budget_df, names="Category", values="Amount", title="Budget Distribution")
        st.plotly_chart(fig, use_container_width=True)

        # Weather forecast
        st.markdown("### ☀ Weather Forecast (°C)")
        weather_df = pd.DataFrame({
            "Day": list(range(1, result["duration"]+1)),
            "Temp": result["weather"]
        })
        fig2 = px.line(weather_df, x="Day", y="Temp", markers=True, title="Expected Temperature")
        st.plotly_chart(fig2, use_container_width=True)

        # Animation for trip (example Lottie)
        st.markdown("### ✨ Trip Animation Preview")
        lottie_url = "https://assets10.lottiefiles.com/packages/lf20_ygiulucl.json"
        lottie_json = load_lottie(lottie_url)
        if lottie_json:
            st_lottie(lottie_json, height=250, key="trip")
        else:
            st.write("Animation could not be loaded.")
