# 1 & 2. List of 5 dictionaries with name, email, and topic fields
registrations = [
    {"name": "Aarav Sharma", "email": "aarav@example.com", "topic": "AI Agents"},
    {"name": "Priya Verma", "email": "", "topic": "Web3 Security"},
    {"name": "Rohan Gupta", "email": "rohan@example.com", "topic": "Cloud Deployment"},
    {"name": "Ananya Singh", "email": None, "topic": "FinTech APIs"},
    {"name": "Kabir Nair", "email": "kabir@example.com", "topic": "Open Innovation"},
]

# 3. Keep only rows with a non-empty email
valid_rows = [row for row in registrations if row.get("email")]

# 4. Create a new payload with only name and topic
payload = [
    {"name": row["name"], "topic": row["topic"]}
    for row in valid_rows
]

# 5. Print the payload
if __name__ == "__main__":
    print(payload)
