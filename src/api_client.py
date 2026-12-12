import json
import os
from pathlib import Path

import requests

API_URL = "https://httpbin.org/get"
OUTPUT_PATH = Path("output.json")


def fetch_event_data(params, timeout=10, mock=False, api_key=None):
    """Fetch data from httpbin.org with query params, optional API key, and timeout.

    When mock=True, returns a local sample response without calling the network
    or requiring an API key.
    """
    if mock:
        return {
            "url": f"{API_URL} (mock)",
            "args": {key: str(value) for key, value in params.items()},
            "mode": "mock",
        }

    key = api_key if api_key is not None else os.getenv("API_KEY")
    headers = {}
    if key:
        headers["Authorization"] = f"Bearer {key}"

    response = requests.get(API_URL, params=params, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response.json()


def build_output(raw_data):
    """Keep only the fields this project needs."""
    return {
        "url": raw_data.get("url"),
        "args": raw_data.get("args", {}),
        "origin": raw_data.get("origin"),
    }


def main():
    params = {
        "event": "Solo Leveling Hackathon",
        "topic": "AI Agents",
    }
    raw_data = fetch_event_data(params=params, timeout=10)
    result = build_output(raw_data)

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=2)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
