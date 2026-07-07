import streamlit as st


def show_alarm(telemetry):

    st.divider()
    st.subheader("🚨 Alarm Sistemi")

    # Batarya Alarmı
    if telemetry["battery"] < 20:
        st.error("🔴 KRİTİK! Batarya Seviyesi Çok Düşük")

    elif telemetry["battery"] < 40:
        st.warning("🟡 Batarya Seviyesi Azalıyor")

    else:
        st.success("🟢 Batarya Normal")

    # Sıcaklık Alarmı
    if telemetry["temperature"] > 35:
        st.error("🌡️ Motor Sıcaklığı Çok Yüksek!")

    elif telemetry["temperature"] > 30:
        st.warning("🌡️ Sıcaklık Yükseliyor")

    else:
        st.success("🌡️ Sıcaklık Normal")

    # İrtifa Kontrolü
    if telemetry["altitude"] > 450:
        st.warning("⚠️ İrtifa Güvenli Sınırın Üzerinde")

    # Hız Kontrolü
    if telemetry["speed"] > 110:
        st.warning("⚠️ Hız Çok Yüksek")