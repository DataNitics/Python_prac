projects = [
    {
        "team": "CodeCrafters",
        "idea": "AI resume screener for campus placements",
        "uses_ai": True,
        "score": 89,
    },
    {
        "team": "EcoTrack",
        "idea": "Smart waste sorting bin monitor",
        "uses_ai": False,
        "score": 84,
    },
    {
        "team": "MediBot",
        "idea": "Symptom checker for rural clinics",
        "uses_ai": True,
        "score": 93,
    },
]

for project in projects:
    ai_tag = "AI" if project["uses_ai"] else "Non-AI"
    print(f"[{ai_tag}] {project['team']}: {project['idea']} — Score: {project['score']}")
