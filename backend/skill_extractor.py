
import re


SKILL_DATABASE = {
    "Programming Languages": [
        "python", "java", "javascript", "c", "c++", "sql"
    ],
    "AI and Machine Learning": [
        "machine learning", "deep learning", "artificial intelligence",
        "natural language processing", "nlp", "computer vision",
        "generative ai", "tensorflow", "pytorch", "scikit-learn"
    ],
    "Web Development": [
        "html", "css", "react", "fastapi", "flask", "django",
        "node.js", "rest api"
    ],
    "Databases": [
        "mysql", "postgresql", "mongodb", "sqlite"
    ],
    "Cloud and DevOps": [
        "aws", "azure", "docker", "kubernetes", "git", "github",
        "terraform"
    ],
    "Data Analytics": [
        "pandas", "numpy", "power bi", "tableau", "excel"
    ]
}


def extract_skills(resume_text):
    """Identify technical skills from resume text."""

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    text = resume_text.lower()
    extracted_skills = {}

    for category, skills in SKILL_DATABASE.items():

        matched_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text):
                matched_skills.append(skill)

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def get_all_skills(extracted_skills):
    """Return all extracted skills in a single list."""

    return [
        skill
        for skills in extracted_skills.values()
        for skill in skills
    ]
