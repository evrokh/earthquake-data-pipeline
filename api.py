import requests
from datetime import datetime, timezone

API_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

API_PARAMS =  {"format" : "geojson",
               "limit" : 100,
               "orderby" : "time"
               }

def get_earthquakes():
    response = requests.get(API_URL, params = API_PARAMS, timeout = 30)
    response.raise_for_status()
    features = response.json()["features"]

    earthquakes = []

    for feature in features:
        properties = feature["properties"]
        coordinates = feature["geometry"]["coordinates"]

        if not coordinates or len(coordinates) < 3:
            continue

        timestamp = properties.get("time")

        event_time = (datetime.fromtimestamp(timestamp / 1000, tz = timezone.utc) if timestamp is not None else None)

        earthquakes.append({
                            "event_id" : feature["id"],
                            "magnitude" : properties.get("mag"),
                            "place" : properties.get("place"),
                            "event_time" : event_time,
                            "longitude" : coordinates[0],
                            "latitude" : coordinates[1],
                            "depth_km" : coordinates[2]
                            })

    return earthquakes





    
    