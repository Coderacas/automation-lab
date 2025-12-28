import requests 
from config import ARCHIVE_URL
from datetime import datetime, timedelta

# Get the current local date and time as a datetime object (naive, no timezone info)
current_time = datetime.now().date()
days_to_subtract = 7
aweekago = current_time - timedelta(days=days_to_subtract)


# print(current_time)
# print(aweekago)


def get_hour_temp(lat, lon, timezone, start=aweekago, end=current_time) -> dict:
    """
    Docstring for get_hour_temp
    
    :param lat: Latitud de la función geocoding
    :param lon: Longitud de la función de geocoding
    :param timezone: Timezone de la función de geocoding
    :param start: A week ago by default 
    :param end: Today
    :return: Temperature data
    :rtype: dict
    """
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": "2025-12-01",
        "end_date": "2025-12-03",
        "hourly": "temperature_2m",
        "timezone": timezone,
    }
    r = requests.get(ARCHIVE_URL, params=params, timeout=60)
    r.raise_for_status()

    data = r.json()


    if "hourly" not in data or "time" not in data["hourly"]:
        raise ValueError("La respuesta no contiene datos horarios válidos")

    return data
