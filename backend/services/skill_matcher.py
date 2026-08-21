from typing import List, Dict


# ==========================================
# CALCULATE INDUSTRY DEMAND
# ==========================================

def calculate_industry_demand(
    job_skills: List[List[Dict]]
) -> List[Dict]:

    total_jobs = len(job_skills)

    if total_jobs == 0:
        return []

    skill_job_counts = {}

    # --------------------------------------
    # Count each skill ONCE per job
    # --------------------------------------

    for skills in job_skills:

        skills_in_current_job = set()

        for skill_data in skills:

            skill = skill_data.get(
                "skill",
                ""
            )

            if not skill:
                continue

            skills_in_current_job.add(
                skill
            )

        for skill in skills_in_current_job:

            if skill not in skill_job_counts:
                skill_job_counts[skill] = 0

            skill_job_counts[skill] += 1

    # --------------------------------------
    # Calculate demand
    # --------------------------------------

    demand_results = []

    for skill, job_count in skill_job_counts.items():

        demand_score = (
            job_count / total_jobs
        )

        demand_results.append({

            "skill": skill,

            "demand_score": round(
                demand_score,
                2
            ),

            "demand_percentage": round(
                demand_score * 100,
                1
            ),

            "job_count": job_count,

            "total_jobs": total_jobs
        })

    # --------------------------------------
    # Highest demand first
    # --------------------------------------

    demand_results.sort(
        key=lambda x: x["demand_score"],
        reverse=True
    )

    return demand_results


# ==========================================
# FIND CURRICULUM COVERAGE
# ==========================================

def calculate_curriculum_strength(
    curriculum_skills: List[Dict]
) -> Dict[str, float]:

    result = {}

    for skill in curriculum_skills:

        skill_name = skill.get(
            "skill",
            ""
        )

        if skill_name:

            # For MVP:
            # presence = 1.0
            #
            # Later we can calculate
            # depth using curriculum evidence.

            result[skill_name] = 1.0

    return result


# ==========================================
# COMBINE INDUSTRY + CURRICULUM
# ==========================================

def match_curriculum_to_industry(
    curriculum_skills: List[Dict],
    demand_results: List[Dict]
) -> List[Dict]:

    curriculum_strength = (
        calculate_curriculum_strength(
            curriculum_skills
        )
    )

    results = []

    # Skills appearing in industry
    for demand in demand_results:

        skill = demand["skill"]

        curriculum_value = (
            curriculum_strength.get(
                skill,
                0.0
            )
        )

        results.append({

            "skill": skill,

            "industry_demand":
                demand["demand_score"],

            "job_count":
                demand["job_count"],

            "total_jobs":
                demand["total_jobs"],

            "curriculum_strength":
                curriculum_value
        })

    return results


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    from document_processor import (
        process_file
    )

    from skill_extractor import (
        extract_skills
    )

    from skill_normalizer import (
        normalize_skills
    )

    # --------------------------------------
    # Load job descriptions
    # --------------------------------------

    jobs_text = process_file(
        "data/sample_jobs.txt"
    )

    # --------------------------------------
    # Split jobs
    # --------------------------------------

    raw_jobs = jobs_text.split(
        "JOB DESCRIPTION"
    )

    job_skills = []

    for job in raw_jobs:

        if not job.strip():
            continue

        extracted = extract_skills(
            job
        )

        normalized = normalize_skills(
            extracted
        )

        job_skills.append(
            normalized
        )

    # --------------------------------------
    # Calculate demand
    # --------------------------------------

    demand = calculate_industry_demand(
        job_skills
    )

    print("\nINDUSTRY DEMAND")
    print("=" * 60)

    for item in demand:

        print(
            f"{item['skill']:<30}"
            f"{item['demand_percentage']:>6}% "
            f"({item['job_count']}/"
            f"{item['total_jobs']} jobs)"
        )