import streamlit as st
import pydeck as pdk
import pandas as pd


def show_map(telemetry):

    st.subheader("🗺️ Canlı İHA Haritası")

    # İlk açılışta rota oluştur
    if "flight_path" not in st.session_state:
        st.session_state.flight_path = []

    # Yeni koordinat ekle
    st.session_state.flight_path.append({
        "lat": telemetry["latitude"],
        "lon": telemetry["longitude"]
    })

    # Son 100 nokta
    st.session_state.flight_path = st.session_state.flight_path[-100:]

    path_df = pd.DataFrame(st.session_state.flight_path)

    # Home noktası
    if "home_location" not in st.session_state:
        st.session_state.home_location = {
            "lat": telemetry["latitude"],
            "lon": telemetry["longitude"]
        }

    home_df = pd.DataFrame([
        st.session_state.home_location
    ])

    drone_df = pd.DataFrame([
        {
            "lat": telemetry["latitude"],
            "lon": telemetry["longitude"]
        }
    ])

    # Drone
    drone_layer = pdk.Layer(
        "ScatterplotLayer",
        data=drone_df,
        get_position="[lon, lat]",
        get_radius=15,
        get_fill_color=[255, 0, 0],
        pickable=True
    )

    # Home
    home_layer = pdk.Layer(
        "ScatterplotLayer",
        data=home_df,
        get_position="[lon, lat]",
        get_radius=15,
        get_fill_color=[0, 255, 0],
        pickable=True
    )

    # Rota
    path_layer = pdk.Layer(
        "PathLayer",
        data=[
            {
                "path": path_df[["lon", "lat"]].values.tolist()
            }
        ],
        get_path="path",
        get_width=5,
        get_color=[0, 150, 255]
    )

    # Kamera
    view = pdk.ViewState(
        latitude=telemetry["latitude"],
        longitude=telemetry["longitude"],
        zoom=15,
        pitch=0
    )

    deck = pdk.Deck(
        layers=[
            path_layer,
            home_layer,
            drone_layer
        ],
        initial_view_state=view,
        map_style=None
    )

    st.pydeck_chart(
        deck,
        use_container_width=True
    )

    st.caption(
        f"📍 Enlem: {telemetry['latitude']} | "
        f"Boylam: {telemetry['longitude']}"
    )