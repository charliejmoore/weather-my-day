"""AirNow API client for fetching current air quality data.

API docs: https://docs.airnowapi.org/
Key endpoints:
- Current Observations by ZIP: https://docs.airnowapi.org/CurrentObservationsByZip/docs

You'll need your API key from .env (AIRNOW_API_KEY).
"""

import os
from dotenv import load_dotenv
from api_helpers import fetch_json

load_dotenv()

AIR_NOW_API_BASE_URL = "https://www.airnowapi.org"
API_KEY = os.getenv("AIRNOW_API_KEY")

def get_current_aqi(zip_code):
    """Fetch current AQI (Air Quality Index) data for a given ZIP code.

    Args:
        zip_code: US ZIP code as a string (e.g., "80301")

    Returns:
        List of pollutants where a pollutant is a dict containing:
        - name (of the pollutant), aqi, and category (i.e., Good, Moderate, etc).
        Returns None if the API call fails or no data is available.
    """
    if not API_KEY:
      raise ValueError("AIRNOW_API_KEY not found in environment")

    url = AIR_NOW_API_BASE_URL + '/aq/observation/zipCode/current'
    params = {
        "zipCode": zip_code,
        "format": "application/json",
        "api_key": API_KEY
    }

    data = fetch_json(url, params=params)

    if data is None:
      return None

    pollutants = []

    for entry in data:
       pollutants.append({
          "name": entry["ParameterName"],
          "aqi": entry["AQI"],
          "category": entry["Category"]["Name"]
       })

    if len(pollutants) == 0:
       return None

    return pollutants


# if __name__ == "__main__":
#     result = get_current_aqi("80122")
#     print(result)
