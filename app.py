import streamlit as st
import pandas as pd

# API Response
api_response = {
    "train_name": "Rajdhani Express",
    "train_number": "12301",
    "route": [
        {"station": "New Delhi",      "arrival": "Source",      "departure": "07:05"},
        {"station": "Kanpur Central", "arrival": "10:10",       "departure": "10:15"},
        {"station": "Allahabad Jn",   "arrival": "12:00",       "departure": "12:10"},
        {"station": "Patna Jn",       "arrival": "16:30",       "departure": "16:40"},
        {"station": "Howrah Jn",      "arrival": "21:30",       "departure": "Destination"}
    ]
}

# Convert to DataFrame
data = []
for stop in api_response["route"]:
    data.append({
        "Station": stop["station"],
        "Arrival": stop["arrival"],
        "Departure": stop["departure"]
    })

df = pd.DataFrame(data)

# ---------------- Streamlit UI ---------------- #

# Title
st.markdown(f"## 🚆 {api_response['train_name']} ({api_response['train_number']})")

# Show table
st.dataframe(df)

# Dropdown for stations
station_list = df["Station"].tolist()
selected_station = st.selectbox("Select a Station", station_list)

# Show selected station details
filtered = df[df["Station"] == selected_station]

arrival = filtered["Arrival"].values[0]
departure = filtered["Departure"].values[0]

st.text(f"Arrival Time: {arrival}")
st.text(f"Departure Time: {departure}")
