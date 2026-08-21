from typing import List, Dict


# ==========================================
# GAP SCORE
# ==========================================

def calculate_gap_score(
    industry_demand: float,
    curriculum_strength: float
) -> float:

    """
    Explainable gap formula:

    gap = industry demand × (1 - curriculum coverage)
    """

    gap = (
        industry_demand
        * (1 - curriculum_strength)
    )

    return round(gap, 2)


# ==========================================
# GAP CATEGORY
# ==========================================

def classify_gap(
    gap_score: float,
    industry_demand: float,
    curriculum_strength: float
) -> str:

    # No meaningful industry demand
    if industry_demand < 0.20:

        return "LOW PRIORITY"

    # Strong curriculum coverage
    if curriculum_strength >= 0.80:

        return "STRONG"

    # Moderate coverage
    if curriculum_strength >= 0.40:

        return "WEAK"

    # High demand + almost no coverage
    if gap_score >= 0.50:

        return "MISSING"

    return "WEAK"


# ==========================================
# PRIORITY
# ==========================================

def calculate_priority(
    gap_score: float,
    industry_demand: float
) -> int:

    """
    Convert gap score into a
    1–10 priority score.
    """

    raw_score = (
        gap_score * 0.7
        +
        industry_demand * 0.3
    )

    priority = round(
        raw_score * 10
    )

    # Keep priority between 1 and 10
    priority = max(
        1,
        min(10, priority)
    )

    return priority


# ==========================================
# GENERATE EVIDENCE
# ==========================================

def generate_evidence(
    skill: str,
    industry_demand: float,
    curriculum_strength: float,
    job_count: int,
    total_jobs: int,
    curriculum_evidence: List[str] | None = None
) -> List[str]:

    evidence = []

    # --------------------------------------
    # Industry evidence
    # --------------------------------------

    percentage = round(
        industry_demand * 100,
        1
    )

    evidence.append(
        f"{skill} appears in "
        f"{job_count} of {total_jobs} "
        f"job descriptions "
        f"({percentage}% demand)."
    )

    # --------------------------------------
    # Curriculum evidence
    # --------------------------------------

    if curriculum_strength == 0:

        evidence.append(
            f"{skill} is not explicitly "
            f"covered in the curriculum."
        )

    elif curriculum_evidence:

        evidence.append(
            f"Curriculum evidence: "
            f"{curriculum_evidence[0][:200]}"
        )

    else:

        evidence.append(
            f"{skill} is present in "
            f"the curriculum."
        )

    return evidence


# ==========================================
# ANALYZE ALL GAPS
# ==========================================

def analyze_gaps(
    matches: List[Dict],
    curriculum_skills: List[Dict]
) -> List[Dict]:

    # --------------------------------------
    # Build curriculum evidence lookup
    # --------------------------------------

    curriculum_lookup = {}

    for skill in curriculum_skills:

        name = skill.get(
            "skill",
            ""
        )

        if name:

            curriculum_lookup[name] = (
                skill.get(
                    "evidence",
                    []
                )
            )

    results = []

    # --------------------------------------
    # Analyze each industry skill
    # --------------------------------------

    for match in matches:

        skill = match["skill"]

        industry_demand = match.get(
            "industry_demand",
            0.0
        )

        curriculum_strength = match.get(
            "curriculum_strength",
            0.0
        )

        job_count = match.get(
            "job_count",
            0
        )

        total_jobs = match.get(
            "total_jobs",
            0
        )

        # Calculate gap
        gap_score = calculate_gap_score(
            industry_demand,
            curriculum_strength
        )

        # Classify
        category = classify_gap(
            gap_score,
            industry_demand,
            curriculum_strength
        )

        # Priority
        priority = calculate_priority(
            gap_score,
            industry_demand
        )

        # Evidence
        evidence = generate_evidence(
            skill=skill,
            industry_demand=industry_demand,
            curriculum_strength=curriculum_strength,
            job_count=job_count,
            total_jobs=total_jobs,
            curriculum_evidence=
                curriculum_lookup.get(
                    skill,
                    []
                )
        )

        results.append({

            "skill": skill,

            "category": category,

            "priority": priority,

            "gap_score": gap_score,

            "industry_demand":
                industry_demand,

            "curriculum_strength":
                curriculum_strength,

            "evidence": evidence
        })

    # --------------------------------------
    # Highest priority first
    # --------------------------------------

    results.sort(
        key=lambda x: x["priority"],
        reverse=True
    )

    return results


# ==========================================
# SUMMARY
# ==========================================

def generate_gap_summary(
    gaps: List[Dict]
) -> Dict:

    strong = 0
    weak = 0
    missing = 0
    low_priority = 0

    for gap in gaps:

        category = gap["category"]

        if category == "STRONG":
            strong += 1

        elif category == "WEAK":
            weak += 1

        elif category == "MISSING":
            missing += 1

        elif category == "LOW PRIORITY":
            low_priority += 1

    return {

        "strong": strong,

        "weak": weak,

        "missing": missing,

        "low_priority": low_priority,

        "total": len(gaps)
    }


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    sample_matches = [

        {
            "skill": "Python",
            "industry_demand": 0.93,
            "job_count": 14,
            "total_jobs": 15,
            "curriculum_strength": 1.0
        },

        {
            "skill": "Docker",
            "industry_demand": 0.80,
            "job_count": 12,
            "total_jobs": 15,
            "curriculum_strength": 0.0
        },

        {
            "skill": "AWS",
            "industry_demand": 0.67,
            "job_count": 10,
            "total_jobs": 15,
            "curriculum_strength": 0.0
        },

        {
            "skill": "Machine Learning",
            "industry_demand": 0.40,
            "job_count": 6,
            "total_jobs": 15,
            "curriculum_strength": 1.0
        }
    ]

    curriculum = [

        {
            "skill": "Python",
            "evidence": [
                "Python Programming course"
            ]
        },

        {
            "skill": "Machine Learning",
            "evidence": [
                "Machine Learning course"
            ]
        }
    ]

    gaps = analyze_gaps(
        sample_matches,
        curriculum
    )

    print("\nGAP ANALYSIS")
    print("=" * 70)

    for gap in gaps:

        print(
            f"\n{gap['skill']}"
        )

        print(
            f"Category: "
            f"{gap['category']}"
        )

        print(
            f"Priority: "
            f"{gap['priority']}/10"
        )

        print(
            f"Gap Score: "
            f"{gap['gap_score']}"
        )

        print(
            f"Industry Demand: "
            f"{gap['industry_demand']}"
        )

        print(
            f"Curriculum Strength: "
            f"{gap['curriculum_strength']}"
        )

        for evidence in gap["evidence"]:

            print(
                f"Evidence: {evidence}"
            )

    print("\nSUMMARY")
    print("=" * 70)

    print(
        generate_gap_summary(gaps)
    )