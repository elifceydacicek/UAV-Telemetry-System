import streamlit as st
import pandas as pd
from datetime import datetime


def show_table(telemetry):

    st.divider()
    st.subheader("📋 Telemetri Kayıtları")

    # İlk açılışta kayıt listesi oluştur
    if "history" not in st.session_state:
        st.session_state.history = []

    # Yeni kayıt ekle
    st.session_state.history.append({
        "Saat": datetime.now().strftime("%H:%M:%S"),
        "Hız (km/s)": telemetry["speed"],
        "İrtifa (m)": telemetry["altitude"],
        "Batarya (%)": telemetry["battery"],
        "Sıcaklık (°C)": telemetry["temperature"],
        "Enlem": telemetry["latitude"],
        "Boylam": telemetry["longitude"],
        "Yön": telemetry["heading"]
    })

    # Son 50 kayıt
    st.session_state.history = st.session_state.history[-50:]

    df = pd.DataFrame(st.session_state.history)

    # İstatistikler
    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Toplam Kayıt", len(df))

    with c2:
        st.metric("Ortalama Hız", f"{df['Hız (km/s)'].mean():.1f} km/s")

    with c3:
        st.metric("Ortalama İrtifa", f"{df['İrtifa (m)'].mean():.1f} m")

    st.divider()

    # Tablo
    st.dataframe(
        df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # CSV İndir
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Telemetriyi CSV Olarak İndir",
        csv,
        "telemetry_log.csv",
        "text/csv",
        use_container_width=True
    )