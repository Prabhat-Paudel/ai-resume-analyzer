
import re

from services.skill_extractor import extract_skills


def match_job(resume_skills, job_description):

    # Normalize resume skills
    resume_skills = [
        skill.strip().lower()
        for skill in (resume_skills or [])
    ]

    # Extract required skills from job description
    required_skills = extract_skills(job_description)

    matched_skills = []
    missing_skills = []

    # Compare skills
    for skill in required_skills:

        if skill.lower() in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Calculate match percentage
    if len(required_skills) > 0:

        match_score = round(
            (len(matched_skills) / len(required_skills)) * 100
        )

    else:
        match_score = 0

    # Generate suggestions
    suggestions = []

    if missing_skills:

        for skill in missing_skills:
            suggestions.append(
                f"Consider learning or gaining experience in {skill}."
            )

    else:

        suggestions.append(
            "Your resume contains all detected skills required by this job."
        )

    if match_score < 40:

        suggestions.append(
            "Improve your resume by adding relevant projects and experience."
        )

    elif match_score < 70:

        suggestions.append(
            "You have a reasonable skill match. Improve the missing skills."
        )

    else:

        suggestions.append(
            "Your resume has a strong skill match for this job."
        )

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "required_skills": required_skills,
        "suggestions": suggestions
    }
