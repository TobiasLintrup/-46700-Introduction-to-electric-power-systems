# Croatia 2024: hourly load (Energy-Charts / ENTSO-E) + wind & solar capacity factors (Renewables.ninja)
# pip install requests pandas

import requests
import pandas as pd

folder = r"C:\Users\User\Documents\9'th Semester\46700 - Introduction to electric power systems"

# 1. Download hourly load for 2024 (local Croatian time, CET)
url = "https://api.energy-charts.info/public_power"
params = {"country": "hr", "start": "2024-01-01T00:00+01:00", "end": "2024-12-31T23:00+01:00"}
data = requests.get(url, params=params).json()
load = next(s["data"] for s in data["production_types"] if s["name"] == "Load")
df = pd.DataFrame({"Load [MW]": load},
                  index=pd.to_datetime(data["unix_seconds"], unit="s", utc=True))

# 2. Read the Renewables.ninja files (3 comment lines on top, time in UTC)
wind = pd.read_csv(folder + r"\ninja-wind-country-HR-current_total-merra2.csv",
                   skiprows=3, index_col="time", parse_dates=True)
solar = pd.read_csv(folder + r"\ninja-pv-country-HR-national-merra2.csv",
                    skiprows=3, index_col="time", parse_dates=True)

# 3. Add wind and solar (national capacity factors, 0-1) next to the load, matched on UTC time
df["Wind CF"] = wind["NATIONAL"]
df["Solar CF"] = solar["NATIONAL"]

# 4. Add local time column and save
df.insert(0, "time_local_CET", df.index.tz_convert("Europe/Zagreb").strftime("%Y-%m-%d %H:%M"))
df.index.name = "time_utc"
df.to_csv(folder + r"\HR_2024_load_wind_solar.csv")
print(df.head(), "\nRows:", len(df))
