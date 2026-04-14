import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.title("📱 Smartphone Addiction Dashboard")

# Input
user_id = st.number_input("Enter User ID", min_value=1, step=1)

# 🔥 Show History
if st.button("Show History"):

    try:
        res = requests.get(f"http://127.0.0.1:8000/history/{int(user_id)}")
        history = res.json()

        df = pd.DataFrame(history)

        st.subheader("📊 Usage History Table")
        st.dataframe(df)

    except:
        st.error("Error fetching history")


# 🔥 Show Graph
if st.button("Show Graph"):

    try:
        res = requests.get(f"http://127.0.0.1:8000/history/{int(user_id)}")
        history = res.json()

        if len(history) == 0:
            st.warning("No data available")
        else:
            times = [item["time_spent"] for item in history]

            plt.figure()
            plt.plot(times)
            plt.xlabel("Session")
            plt.ylabel("Time Spent")

            st.pyplot(plt)

    except:
        st.error("Error generating graph")