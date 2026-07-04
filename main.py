import os
import requests
from weather import get_current_weather
from decisions import will_it_rain_in_near_future
from dotenv import load_dotenv

load_dotenv()

HOME_LAT = os.getenv("HOME_LAT")
HOME_LON = os.getenv("HOME_LON")
WEATHER_NTFY_URL = os.getenv("WEATHER_NTFY_URL")

def main():
  weather_data = get_current_weather(HOME_LAT, HOME_LON)
  should_alert = will_it_rain_in_near_future(weather_data)
  if should_alert:
      print("Rain expected!")
      requests.post(WEATHER_NTFY_URL, data="🌧️ Rain is expected in the near future",
                    headers={"Title": "Weather Alert"})

if __name__ == "__main__":
    main()
