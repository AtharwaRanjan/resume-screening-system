import re

# Predefined skill list (you can expand this later)
SKILLS_DB = [
    "java", "python", "c++", "javascript",
    "html", "css", "react", "node",
    "spring", "spring boot",
    "mysql", "sql",
    "machine learning", "data structures", "algorithms",
    "git", "rest api"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found_skills.append(skill)

    return list(set(found_skills))