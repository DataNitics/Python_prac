import json
from pathlib import Path

INPUT_PATH = Path("sample_input/registrations.json")


def main():
    with INPUT_PATH.open("r", encoding="utf-8") as file:
        registrations = json.load(file)

    for row in registrations:
        print(f"{row['name']} - {row['topic']}")


if __name__ == "__main__":
    main()
