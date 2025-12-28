
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

CITY = "Queretaro"
COUNTRY_CODE = "MX"
LANGUAGE = "es"

# Para aprender: rango corto primero (7 días)
START_DATE = "2025-12-01"
END_DATE   = "2025-12-07"

HOURLY_VARS = [
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "wind_speed_10m",
]

TIMEZONE = "auto"
RAW_DATA_PATH = "data/raw"
PROCESSED_DATA_PATH = "data/processed"
