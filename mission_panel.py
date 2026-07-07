import streamlit as st
from datetime import datetime


def show_mission_panel():

    if "mission_start" not in st.session_state:
        st.session_state.mission_start = datetime.now()

    elapsed = datetime.now() - st.session_state.mission_start

    saat = elapsed.seconds // 3600
    dakika = (elapsed.seconds % 3600) // 60
    saniye = elapsed.seconds % 60

    st.subheader("📋 Görev Bilgileri")

    st.info(
        f"""
🛰️ UAV ID : UAV-01

👨‍✈️ Pilot : Elif Ceyda

🎯 Görev : Keşif

📡 GPS : Aktif

📶 Bağlantı : Güçlü

⏱️ Süre : {saat:02}:{dakika:02}:{saniye:02}
"""
    )