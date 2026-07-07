import streamlit as st

from telemetry_generator import get_telemetry
from sidebar import show_sidebar
from charts import show_charts
from telemetry_table import show_table
from alarm import show_alarm
from map_utils import show_map
from mission_panel import show_mission_panel

# ==========================================
# SAYFA AYARLARI
# ==========================================

st.set_page_config(
    page_title="İHA Yer Kontrol İstasyonu",
    page_icon="🛰️",
    layout="wide"
)

# ==========================================
# BAŞLIK
# ==========================================

st.title("🛰️ İHA Yer Kontrol İstasyonu")
st.write("Gerçek zamanlı telemetri izleme sistemi")

# ==========================================
# TELEMETRİ VERİLERİ
# ==========================================

telemetry = get_telemetry()

# ==========================================
# SOL KONTROL PANELİ
# ==========================================

show_sidebar(telemetry)

# ==========================================
# ANA EKRAN
# ==========================================

left, right = st.columns([2, 1])

# Sol tarafta harita
with left:
    show_map(telemetry)

# Sağ tarafta telemetri ve görev bilgileri
with right:

    st.subheader("📊 Anlık Telemetri")

    st.metric("🚀 Hız", f'{telemetry["speed"]} km/s')
    st.metric("📍 İrtifa", f'{telemetry["altitude"]} m')
    st.metric("🔋 Batarya", f'%{telemetry["battery"]}')
    st.metric("🌡️ Sıcaklık", f'{telemetry["temperature"]} °C')

    st.divider()

    show_mission_panel()

# ==========================================
# GRAFİKLER
# ==========================================

show_charts(telemetry)

# ==========================================
# TELEMETRİ TABLOSU
# ==========================================

show_table(telemetry)

# ==========================================
# ALARM SİSTEMİ
# ==========================================

show_alarm(telemetry)