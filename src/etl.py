import requests
import pandas as pd
from sqlalchemy import create_engine, text

CITIES = [
    {"city": "Pretoria", "latitude": -25.7449, "longitude": 28.1878},
    {"city": "Johannesburg", "latitude": -26.2041, "longitude": 28.0473},
    {"city": "Cape Town", "latitude": -33.9249, "longitude": 18.4241},
    {"city": "Durban", "latitude": -29.8587, "longitude": 31.0218},
]

url = "https://" + "api." + "open-meteo.com" + "/v1/forecast"

frames = []
for loc in CITIES:
    params = {
        "latitude": loc["latitude"],
        "longitude": loc["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Africa/Johannesburg",
    }
    daily = requests.get(url, params=params, timeout=30).json()["daily"]
    city_df = pd.DataFrame({
        "city": loc["city"],
        "day": pd.to_datetime(daily["time"]).date,
        "temp_max": daily["temperature_2m_max"],
        "temp_min": daily["temperature_2m_min"],
        "precip_mm": daily["precipitation_sum"],
    })
    frames.append(city_df)

df = pd.concat(frames, ignore_index=True).dropna(subset=["temp_max"])

engine = create_engine("postgresql+psycopg://postgres:pass@localhost:5432/postgres")
sql = text("""
    INSERT INTO weather_daily
    VALUES (:city, :day, :temp_max, :temp_min, :precip_mm)
    ON CONFLICT (city, day) DO UPDATE SET
        temp_max = EXCLUDED.temp_max,
        temp_min = EXCLUDED.temp_min,
        precip_mm = EXCLUDED.precip_mm
""")

with engine.begin() as conn:
    conn.execute(sql, df.to_dict("records"))

print(len(df), "rows loaded")
