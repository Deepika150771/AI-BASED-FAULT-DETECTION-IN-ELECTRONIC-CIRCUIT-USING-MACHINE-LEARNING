import streamlit as st

st.title("AI-Based Fault Detection System")

st.write("Enter circuit parameters to detect fault")

voltage = st.number_input("Enter Voltage (V)", min_value=0.0)
current = st.number_input("Enter Current (A)", min_value=0.0)

if st.button("Detect Fault"):
    if current < 0.02:
        st.warning("⚠️ Open Circuit Fault")
    elif current > 0.08:
        st.error("🔥 Short Circuit Fault")
    else:
        st.success("✅ Normal Circuit")
