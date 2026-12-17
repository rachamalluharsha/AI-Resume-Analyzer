
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load the pre-trained AI language model
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_match_score(resume_text, job_description):
    """
    Compare resume and job description using semantic similarity.
    """

    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume and job description cannot be empty.")

    resume_embedding = model.encode([resume_text])
    job_embedding = model.encode([job_description])

    similarity = cosine_similarity(
        resume_embedding,
        job_embedding
    )[0][0]

    score = round(float(similarity) * 100, 2)

    return max(0, min(100, score))


def analyze_resume_match(resume_text, job_description):
    """Generate a basic resume matching report."""

    score = calculate_match_score(
        resume_text,
        job_description
    )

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
