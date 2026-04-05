from __future__ import annotations

import json
from dataclasses import dataclass
from urllib.parse import quote
from urllib.request import Request, urlopen


@dataclass
class WeatherSummary:
    location: str
    temp_c: str
    description: str
    humidity: str


def get_weather_summary(location: str = "New York") -> WeatherSummary | None:
    """Return a compact weather summary via wttr.in public API.

    Falls back to None when unavailable so startup still works offline.
    """
    try:
        safe_location = quote(location)
        url = f"https://wttr.in/{safe_location}?format=j1"
        request = Request(url, headers={"User-Agent": "jarvis-local-assistant/1.0"})
        with urlopen(request, timeout=4) as response:
            payload = json.loads(response.read().decode("utf-8"))

        current = payload["current_condition"][0]
        area = payload.get("nearest_area", [{}])[0]
        city = area.get("areaName", [{"value": location}])[0]["value"]

        return WeatherSummary(
            location=city,
            temp_c=current.get("temp_C", "n/a"),
            description=current.get("weatherDesc", [{"value": "n/a"}])[0]["value"],
            humidity=current.get("humidity", "n/a"),
        )
    except Exception:
        return None
