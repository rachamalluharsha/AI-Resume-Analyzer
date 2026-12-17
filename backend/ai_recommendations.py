
from skill_extractor import extract_skills, get_all_skills


def analyze_skill_gap(resume_text, job_description):
    """Compare candidate skills with job description skills."""

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    candidate_list = get_all_skills(resume_skills)
    required_list = get_all_skills(required_skills)

    candidate_set = set(candidate_list)
    required_set = set(required_list)

    matched_skills = sorted(candidate_set.intersection(required_set))
    missing_skills = sorted(required_set - candidate_set)

    if required_set:
        skill_match_percentage = round(
            len(matched_skills) / len(required_set) * 100, 2
        )
    else:
        skill_match_percentage = 0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": skill_match_percentage
    }


def generate_recommendations(resume_text, job_description):
    """Generate actionable resume improvement suggestions."""

    analysis = analyze_skill_gap(resume_text, job_description)

    recommendations = []

    missing_skills = analysis["missing_skills"]
    matched_skills = analysis["matched_skills"]

    if missing_skills:
        recommendations.append(
            "Consider learning or demonstrating these required skills: "
            + ", ".join(missing_skills)
        )
    else:
        recommendations.append(
            "Your resume contains all the skills identified in the job description."
        )

    if matched_skills:
        recommendations.append(
            "Highlight your experience with: "
            + ", ".join(matched_skills)
        )

    if len(resume_text.split()) < 100:
        recommendations.append(
            "Add more details about your projects, experience and achievements."
        )

    recommendations.append(
        "Include measurable project outcomes and relevant accomplishments."
    )

    return {
        "skill_analysis": analysis,
        "recommendations": recommendations
    }
