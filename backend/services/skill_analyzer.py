def analyze_skill_gap(curriculum_skills, job_skills):
    curriculum_set = set(skill.lower() for skill in curriculum_skills)
    job_set = set(skill.lower() for skill in job_skills)

    matched_skills = curriculum_set.intersection(job_set)
    missing_skills = job_set - curriculum_set

    coverage = 0

    if job_set:
        coverage = round((len(matched_skills) / len(job_set)) * 100, 2)

    return {
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills),
        "coverage_percentage": coverage
    }