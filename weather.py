""" National Weather Service API client for fetching current weather data.

API docs: https://api.weather.gov/
"""
import os
from dotenv import load_dotenv
from api_helpers import fetch_json

load_dotenv()

USER_EMAIL = os.getenv("USER_EMAIL")
HOME_LAT = os.getenv("HOME_LAT")
HOME_LON = os.getenv("HOME_LON")
BASE_WEATHER_SERVICE_URL = "https://api.weather.gov"

def get_current_weather(latitude, longitude):
  """Fetch current weather data for a given ZIP code.

    Args:
      latitude: Number in decimal degrees (North positive, South negative).
      longitude: Number in decimal degrees (East positive, West negative).

    Returns:
      TBD
  """
  if not USER_EMAIL:
    raise ValueError("USER_EMAIL not found in environment")

  headers = {
    "User-Agent": f"({USER_EMAIL})"
  }
  url = BASE_WEATHER_SERVICE_URL + f"/points/{latitude},{longitude}"

    # Returns metadata about this location, including a url for the forecast
  response_data = fetch_json(url, headers=headers)

  if response_data is None:
    return None

  forecast_url = response_data["properties"]["forecast"]

  # Returns ~week of forecast for the location, with an entry for day and night of each day.
  forecast_data = fetch_json(forecast_url, headers=headers)

  if forecast_data is None:
    return None

  # For now, grab the first 3 periods. Depending on the time this data was queried, this may be day-night-day, or night-day-night etc.
  three_periods = forecast_data["properties"]["periods"][0:3]
  processed_forecast_data = process_forecast_period_data(three_periods)
  return processed_forecast_data


def process_forecast_period_data(data):
  """Takes a list of raw forecast periods from the NWS API and extracts weather aspects that we need for this project.

    Returns a list of dictionaries containing weather elements of interest.
  """

  processed_forecast_data = []

  for d in data:
    processed_forecast_data.append({
      "name": d["name"],
      "is_daytime": d["isDaytime"],
      "temperature": d["temperature"],
      "probability_of_precipitation_percent": d["probabilityOfPrecipitation"]["value"],
      "wind_speed": d["windSpeed"],
      "wind_direction": d["windDirection"],
      "detailed_forecast": d["detailedForecast"]
    })

  return processed_forecast_data


# if __name__ == "__main__":
#     result = get_current_weather(HOME_LAT, HOME_LON)
#     print(result)


