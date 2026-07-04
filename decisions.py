def will_it_rain_in_near_future(weather_data):
  """Check if any of the next 3 periods mentions rain or rainy conditions."""
  keywords = ["rain", "storm", "shower", "thunderstorm"]

  for period in weather_data:
    forecast_text = period["detailed_forecast"].lower()

    if period["probability_of_precipitation_percent"] >= 50:
      return True
    elif any(keyword in forecast_text for keyword in keywords):
      return True

  return False
