import streamlit as st
import pandas as pd


def show_charts(telemetry):

    st.divider()

    st.subheader("📈 Telemetri Grafikleri")

    # İlk açılışta geçmiş verileri oluştur
    if "speed_history" not in st.session_state:
        st.session_state.speed_history = []

    if "altitude_history" not in st.session_state:
        st.session_state.altitude_history = []

    if "battery_history" not in st.session_state:
        st.session_state.battery_history = []

    if "temperature_history" not in st.session_state:
        st.session_state.temperature_history = []

    # Yeni verileri ekle
    st.session_state.speed_history.append(telemetry["speed"])
    st.session_state.altitude_history.append(telemetry["altitude"])
    st.session_state.battery_history.append(telemetry["battery"])
    st.session_state.temperature_history.append(telemetry["temperature"])

    # Son 30 kayıt
    st.session_state.speed_history = st.session_state.speed_history[-30:]
    st.session_state.altitude_history = st.session_state.altitude_history[-30:]
    st.session_state.battery_history = st.session_state.battery_history[-30:]
    st.session_state.temperature_history = st.session_state.temperature_history[-30:]

    col1, col2 = st.columns(2)

    with col1:

        st.write("### 🚀 Hız")

        speed_df = pd.DataFrame(
            st.session_state.speed_history,
            columns=["km/s"]
        )

        st.line_chart(speed_df)

        st.write("### 📍 İrtifa")

        altitude_df = pd.DataFrame(
            st.session_state.altitude_history,
            columns=["Metre"]
        )

        st.line_chart(altitude_df)

    with col2:

        st.write("### 🔋 Batarya")

        battery_df = pd.DataFrame(
            st.session_state.battery_history,
            columns=["%"]
        )

        st.line_chart(battery_df)

        st.write("### 🌡️ Sıcaklık")

        temperature_df = pd.DataFrame(
            st.session_state.temperature_history,
            columns=["°C"]
        )

        st.line_chart(temperature_df)