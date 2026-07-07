import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from telemetry_generator import get_telemetry

# ==================================================
# SAYFA AYARLARI
# ==================================================

st.set_page_config(
    page_title="İHA Yer Kontrol İstasyonu",
    page_icon="🛰️",
    layout="wide"
)

# ==================================================
# BAŞLIK
# ==================================================

st.title("🛰️ İHA Yer Kontrol İstasyonu")
st.write("Gerçek zamanlı telemetri izleme sistemi")

# ==================================================
# SOL KONTROL PANELİ
# ==================================================

st.sidebar.title("🎮 Kontrol Paneli")
st.sidebar.divider()

st.sidebar.success("🟢 Sistem Hazır")
st.sidebar.write("UAV ID : UAV-01")
st.sidebar.write("Pilot : Operatör")

st.sidebar.divider()

ucus = st.sidebar.button("🛫 Uçuşu Başlat")
acil = st.sidebar.button("🚨 Acil Durum")
eve_don = st.sidebar.button("🏠 Eve Dön (RTL)")

# ==================================================
# TELEMETRİ
# ==================================================

telemetry = get_telemetry()

# ==================================================
# TELEMETRİ GEÇMİŞİ
# ==================================================
# ==========================================
# UÇUŞ ROTASI
# ==========================================

if "flight_path" not in st.session_state:
    st.session_state.flight_path = []

st.session_state.flight_path.append(
    [
        telemetry["latitude"],
        telemetry["longitude"]
    ]
)

# Son 100 noktayı tut
st.session_state.flight_path = st.session_state.flight_path[-100:]
if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append({
    "Hız (km/s)": telemetry["speed"],
    "İrtifa (m)": telemetry["altitude"],
    "Batarya (%)": telemetry["battery"],
    "Sıcaklık (°C)": telemetry["temperature"],
    "Yön": telemetry["heading"]
})

st.session_state.history = st.session_state.history[-20:]

# ==================================================
# GRAFİK VERİLERİ
# ==================================================

if "speed_history" not in st.session_state:
    st.session_state.speed_history = []

if "altitude_history" not in st.session_state:
    st.session_state.altitude_history = []

if "battery_history" not in st.session_state:
    st.session_state.battery_history = []

st.session_state.speed_history.append(telemetry["speed"])
st.session_state.altitude_history.append(telemetry["altitude"])
st.session_state.battery_history.append(telemetry["battery"])

st.session_state.speed_history = st.session_state.speed_history[-30:]
st.session_state.altitude_history = st.session_state.altitude_history[-30:]
st.session_state.battery_history = st.session_state.battery_history[-30:]

# ==================================================
# TELEMETRİ KARTLARI
# ==================================================

st.subheader("📊 Telemetri Bilgileri")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🚀 Hız", f'{telemetry["speed"]} km/s')

with col2:
    st.metric("📍 İrtifa", f'{telemetry["altitude"]} m')

with col3:
    st.metric("🔋 Batarya", f'%{telemetry["battery"]}')

with col4:
    st.metric("🌡️ Sıcaklık", f'{telemetry["temperature"]} °C')

# ==================================================
# SİSTEM DURUMU
# ==================================================

st.divider()

st.subheader("📡 Sistem Bilgileri")

c1, c2 = st.columns(2)

with c1:
    st.success("🟢 İHA Bağlantısı Aktif")

with c2:
    st.info(f"🧭 Uçuş Yönü : {telemetry['heading']}")

# ==================================================
# HARİTA
# ==================================================

st.divider()

st.subheader("🗺️ İHA Konumu")

harita = folium.Map(
    location=[
        telemetry["latitude"],
        telemetry["longitude"]
    ],
    zoom_start=15,
    tiles="OpenStreetMap"
)

folium.Marker(
    location=[
        telemetry["latitude"],
        telemetry["longitude"]
    ],
    popup="UAV-01",
    tooltip="İHA Konumu",
    icon=folium.Icon(
        color="red",
        icon="plane"
    )
).add_to(harita)

# Uçuş rotasını çiz
folium.PolyLine(
    st.session_state.flight_path,
    color="blue",
    weight=4,
    opacity=0.8
).add_to(harita)

st_folium(
    harita,
    use_container_width=True,
    height=500
)

# ==================================================
# GRAFİKLER
# ==================================================

st.divider()

st.subheader("📈 Telemetri Grafikleri")

g1, g2 = st.columns(2)

with g1:
    st.write("🚀 Hız")
    st.line_chart(st.session_state.speed_history)

    st.write("📍 İrtifa")
    st.line_chart(st.session_state.altitude_history)

with g2:
    st.write("🔋 Batarya")
    st.line_chart(st.session_state.battery_history)

# ==================================================
# GÖREV DURUMU
# ==================================================

st.divider()

st.subheader("🚨 Görev Durumu")

if ucus:
    st.success("🛫 İHA göreve başarıyla başladı.")

if acil:
    st.error("🚨 ACİL DURUM! Operatör müdahalesi gerekiyor.")

if eve_don:
    st.warning("🏠 İHA başlangıç noktasına dönüyor (RTL).")

# ==================================================
# TELEMETRİ TABLOSU
# ==================================================

st.divider()

st.subheader("📋 Son Telemetri Kayıtları")

df = pd.DataFrame(st.session_state.history)

st.dataframe(
    df.iloc[::-1],
    use_container_width=True,
    hide_index=True
)

# ==================================================
# CSV RAPORU
# ==================================================

st.divider()

st.subheader("💾 Telemetri Raporu")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Telemetriyi CSV Olarak İndir",
    data=csv,
    file_name="telemetry_log.csv",
    mime="text/csv"
)