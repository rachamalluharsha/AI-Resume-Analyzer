
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text, job_description):
    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume and job description cannot be empty.")

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def analyze_resume_match(resume_text, job_description):
    score = calculate_match_score(resume_text, job_description)

    if score >= 75:
        status = "Excellent Match"
    elif score >= 55:
        status = "Good Match"
    elif score >= 35:
        status = "Moderate Match"
    else:
        status = "Low Match"

    return {
        "match_score": score,
        "status": status
    }
