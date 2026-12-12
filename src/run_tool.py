from processor import build_valid_payload

REGISTRATIONS = [
    {"name": "Aarav Sharma", "email": "aarav@example.com", "topic": "AI Agents"},
    {"name": "Priya Verma", "email": "", "topic": "Web3 Security"},
    {"name": "Rohan Gupta", "email": "rohan@example.com", "topic": "Cloud Deployment"},
    {"name": "Ananya Singh", "email": None, "topic": "FinTech APIs"},
    {"name": "Kabir Nair", "email": "kabir@example.com", "topic": "Open Innovation"},
]


def main():
    payload = build_valid_payload(REGISTRATIONS)
    print(payload)


if __name__ == "__main__":
    main()
