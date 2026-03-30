SKILLS = [
    "python", "sql", "java", "c++",
    "machine learning", "deep learning",
    "nlp", "fastapi", "rest api",
    "backend", "frontend", "react",
    "docker", "cloud"
]

def extract_skills(text):
    """
    Input: raw text (resume or job description)
    Output: list of detected skills
    """
    text = text.lower()
    matched_skills = []

    for skill in SKILLS:
        if skill in text:
            matched_skills.append(skill)

    return matched_skills
