import requests
from config import GEOCODING_URL



def geocode(city: str, country_code: str = "MX") -> dict:
    """
    :param city: Ciudad
    :type city: str
    :param country_code: Country
    :type country_code: str
    :return: Description
    :rtype: dict
    """
    params = {
        "name": city,
        "count": 1,
        "language": "es",
        "format": "json",
        "countryCode": country_code,
    }

    r = requests.get(GEOCODING_URL, params=params, timeout=30)
    r.raise_for_status()

    data = r.json()
    results = data.get("results")

    if not results:
        raise ValueError(f"No encontré resultados para: {city}")

    return results[0]
