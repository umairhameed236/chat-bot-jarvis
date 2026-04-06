from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from urllib.request import Request, urlopen


@dataclass
class RealtimeSnapshot:
    iso_time: str
    weekday: str
    timezone: str
    location: str


def _detect_location() -> str:
    try:
        req = Request("https://ipapi.co/json/", headers={"User-Agent": "jarvis-local-assistant/1.0"})
        with urlopen(req, timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
        city = payload.get("city") or "Unknown City"
        region = payload.get("region") or "Unknown Region"
        country = payload.get("country_name") or "Unknown Country"
        return f"{city}, {region}, {country}"
    except Exception:
        return "Location unavailable"


def get_realtime_snapshot() -> RealtimeSnapshot:
    now = datetime.now().astimezone()
    return RealtimeSnapshot(
        iso_time=now.isoformat(timespec="seconds"),
        weekday=now.strftime("%A"),
        timezone=str(now.tzinfo),
        location=_detect_location(),
    )
