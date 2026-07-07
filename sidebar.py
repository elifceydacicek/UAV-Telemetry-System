import streamlit as st


def show_sidebar(telemetry):

    st.sidebar.title("🛰️ Yer Kontrol İstasyonu")

    st.sidebar.markdown("---")

    st.sidebar.success("🟢 Sistem Aktif")

    st.sidebar.write("**İHA:** UAV-01")
    st.sidebar.write("**Pilot:** Elif Ceyda")
    st.sidebar.write("**Durum:** Görev Hazır")

    st.sidebar.markdown("---")

    st.sidebar.subheader("📡 Canlı Telemetri")

    st.sidebar.metric(
        "🚀 Hız",
        f'{telemetry["speed"]} km/s'
    )

    st.sidebar.metric(
        "📍 İrtifa",
        f'{telemetry["altitude"]} m'
    )

    st.sidebar.metric(
        "🔋 Batarya",
        f'%{telemetry["battery"]}'
    )

    st.sidebar.metric(
        "🌡️ Sıcaklık",
        f'{telemetry["temperature"]} °C'
    )

    st.sidebar.metric(
        "🧭 Yön",
        telemetry["heading"]
    )

    st.sidebar.markdown("---")

    st.sidebar.subheader("🎮 Kontroller")

    st.sidebar.button(
        "🛫 Uçuşu Başlat",
        use_container_width=True
    )

    st.sidebar.button(
        "🏠 Eve Dön (RTL)",
        use_container_width=True
    )

    st.sidebar.button(
        "🚨 Acil Durum",
        use_container_width=True
    )

    st.sidebar.markdown("---")

    st.sidebar.caption("Version 2.0")