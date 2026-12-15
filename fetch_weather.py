import os
import time

import pandas as pd
import requests

STANDORTE = {
    "Rheinebene_Karlsruhe": (49.01, 8.40),
    "Neckartal_Stuttgart": (48.78, 9.18),
    "Schwaebische_Alb_Stoetten": (48.67, 9.86),
    "Bodensee_Friedrichshafen": (47.66, 9.48),
}

JAHRE = range(2020, 2026)
URL = "https://" + "api.brightsky.dev/weather"

RELEVANTE_SPALTEN = [
    "timestamp",
    "temperature",
    "solar",
    "wind_speed",
    "cloud_cover",
    "precipitation",
    "relative_humidity",
]

alle_daten = []

for standort_name, (lat, lon) in STANDORTE.items():
    print(f"Lade Daten für {standort_name}...")
    standort_dfs = []

    for jahr in JAHRE:
        params = {
            "lat": lat,
            "lon": lon,
            "date": f"{jahr}-01-01",
            "last_date": f"{jahr}-12-31",
            "tz": "Europe/Berlin",
        }
        response = requests.get(URL, params=params)
        response.raise_for_status()

        weather_data = response.json().get("weather", [])
        if weather_data:
            df_jahr = pd.DataFrame(weather_data)
            vorhandene_spalten = [c for c in RELEVANTE_SPALTEN if c in df_jahr.columns]
            df_jahr = df_jahr[vorhandene_spalten].copy()
            df_jahr = df_jahr[df_jahr["timestamp"].str.startswith(str(jahr))]
            standort_dfs.append(df_jahr)

        time.sleep(0.2)

    df_standort = pd.concat(standort_dfs, ignore_index=True)
    df_standort["standort"] = standort_name
    alle_daten.append(df_standort)

df_gesamt = pd.concat(alle_daten, ignore_index=True)

os.makedirs("data", exist_ok=True)
output_file = "data/wetterdaten_bw_2020_2025.csv"
df_gesamt.to_csv(output_file, index=False, sep=";", decimal=",")

print(
    f"\nFertig! {len(df_gesamt)} Zeilen für {len(STANDORTE)} Standorte in '{output_file}' gespeichert."
)

