import argparse
import json
from pathlib import Path

from api_client import fetch_event_data
from processor import build_valid_payload

DEFAULT_INPUT_PATH = Path("sample_input/registrations.json")
DEFAULT_OUTPUT_PATH = Path("output.json")


def load_registrations(path):
    """Load registration records from a JSON file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Filter registrations and echo summary metadata via API or mock mode."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT_PATH,
        help="Path to input JSON file (default: sample_input/registrations.json)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Path to output JSON file (default: output.json)",
    )
    parser.add_argument(
        "--mock",
        action="store_true",
        help="Run with a local mock API response (no network or API_KEY needed)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    registrations = load_registrations(args.input)
    valid_payload = build_valid_payload(registrations)

    api_data = fetch_event_data(
        params={
            "event": "Solo Leveling Hackathon",
            "valid_count": len(valid_payload),
        },
        timeout=10,
        mock=args.mock,
    )

    result = {
        "mode": "mock" if args.mock else "live",
        "valid_count": len(valid_payload),
        "registrations": valid_payload,
        "api_echo": {
            "url": api_data.get("url"),
            "args": api_data.get("args", {}),
        },
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=2)

    print(f"Processed {len(registrations)} registrations -> {len(valid_payload)} valid ({result['mode']} mode).")
    print(f"Saved result to {args.output}")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
