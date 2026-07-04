import os
from weather import get_current_weather
from decisions import will_it_rain_in_near_future
from dotenv import load_dotenv

load_dotenv()

HOME_LAT = os.getenv("HOME_LAT")
HOME_LON = os.getenv("HOME_LON")

def main():
  weather_data = get_current_weather(HOME_LAT, HOME_LON)
  should_alert = will_it_rain_in_near_future(weather_data)
  if should_alert:
      print("Rain expected!")

if __name__ == "__main__":
    main()
