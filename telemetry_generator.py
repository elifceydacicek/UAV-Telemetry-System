import random

# Başlangıç telemetri verileri
telemetry = {
    "speed": 90,
    "altitude": 250,
    "battery": 100.0,
    "temperature": 28,
    "latitude": 36.560000,
    "longitude": 32.040000,
    "heading": "North"
}


def get_telemetry():
    """Sahte İHA telemetri verisi üretir."""

    # Hız
    telemetry["speed"] += random.randint(-2, 2)
    telemetry["speed"] = max(70, min(120, telemetry["speed"]))

    # İrtifa
    telemetry["altitude"] += random.randint(-4, 4)
    telemetry["altitude"] = max(150, min(500, telemetry["altitude"]))

    # Sıcaklık
    telemetry["temperature"] += random.randint(-1, 1)
    telemetry["temperature"] = max(20, min(40, telemetry["temperature"]))

    # Batarya
    telemetry["battery"] -= 0.1
    telemetry["battery"] = round(max(0, telemetry["battery"]), 1)

    # Konum (her çağrıda biraz ilerlesin)
    telemetry["latitude"] += 0.00005
    telemetry["longitude"] += 0.00003

    # Rastgele yön
    telemetry["heading"] = random.choice([
        "North",
        "South",
        "East",
        "West",
        "North-East",
        "North-West",
        "South-East",
        "South-West"
    ])

    return telemetry