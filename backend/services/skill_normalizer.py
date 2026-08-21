from typing import Dict, List


# ==========================================
# SKILL ALIASES
# ==========================================

SKILL_ALIASES = {

    # Programming
    "python programming": "Python",
    "python development": "Python",
    "python developer": "Python",

    "javascript programming": "JavaScript",
    "js": "JavaScript",

    "typescript programming": "TypeScript",
    "ts": "TypeScript",

    # Data Structures
    "dsa": "Data Structures and Algorithms",
    "data structures & algorithms":
        "Data Structures and Algorithms",
    "data structures and algorithms":
        "Data Structures and Algorithms",

    # Machine Learning
    "ml": "Machine Learning",
    "machine-learning": "Machine Learning",
    "machine learning algorithms":
        "Machine Learning",

    "dl": "Deep Learning",
    "deep-learning": "Deep Learning",

    # Artificial Intelligence
    "ai": "Artificial Intelligence",
    "artificial-intelligence":
        "Artificial Intelligence",

    "genai": "Generative AI",
    "gen ai": "Generative AI",
    "generative-ai": "Generative AI",

    "llm": "Large Language Models",
    "llms": "Large Language Models",
    "large language model":
        "Large Language Models",

    # Databases
    "database management system":
        "Database Management",

    "dbms": "Database Management",

    "structured query language":
        "SQL",

    # Version control
    "version control": "Git",
    "git version control": "Git",

    "github actions": "CI/CD",

    # Cloud
    "amazon web services": "AWS",
    "amazon aws": "AWS",

    "microsoft azure": "Azure",

    "google cloud platform": "Google Cloud",
    "google cloud": "Google Cloud",

    # Containers
    "containerization": "Docker",
    "docker containers": "Docker",

    "k8s": "Kubernetes",

    # DevOps
    "continuous integration":
        "CI/CD",

    "continuous delivery":
        "CI/CD",

    "continuous integration and deployment":
        "CI/CD",

    "continuous integration/continuous deployment":
        "CI/CD",

    # Web
    "reactjs": "React",
    "react.js": "React",

    "nodejs": "Node.js",
    "node js": "Node.js",

    # APIs
    "restful api": "REST APIs",
    "restful apis": "REST APIs",
    "rest api": "REST APIs",

    # Security
    "cybersecurity": "Cyber Security",
    "cyber-security": "Cyber Security",

    # Data
    "data engineering": "Data Engineering",
    "data-engineering": "Data Engineering",

    "data warehouse": "Data Warehousing",

    "apache airflow": "Apache Airflow",

    # Testing
    "unit-testing": "Unit Testing",
    "software testing": "Software Testing"
}


# ==========================================
# NORMALIZE ONE SKILL
# ==========================================

def normalize_skill(skill: str) -> str:

    if not skill:
        return ""

    cleaned = skill.strip().lower()

    # Direct alias match
    if cleaned in SKILL_ALIASES:
        return SKILL_ALIASES[cleaned]

    # Already normalized skill
    for alias, normalized in SKILL_ALIASES.items():

        if cleaned == normalized.lower():
            return normalized

    # Basic formatting fallback
    return skill.strip()


# ==========================================
# NORMALIZE SKILL LIST
# ==========================================

def normalize_skills(
    skills: List[Dict]
) -> List[Dict]:

    normalized_skills = {}

    for item in skills:

        original_skill = item.get(
            "skill",
            ""
        )

        normalized = normalize_skill(
            original_skill
        )

        if not normalized:
            continue

        if normalized not in normalized_skills:

            normalized_skills[normalized] = {
                "skill": normalized,
                "category": item.get(
                    "category",
                    "other"
                ),
                "evidence": []
            }

        evidence = item.get(
            "evidence",
            ""
        )

        if evidence:

            normalized_skills[
                normalized
            ]["evidence"].append(evidence)

    return list(
        normalized_skills.values()
    )


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    test_skills = [

        {
            "skill": "Python programming",
            "category": "programming",
            "evidence": "Python programming experience"
        },

        {
            "skill": "ML",
            "category": "ai",
            "evidence": "Experience with ML models"
        },

        {
            "skill": "DSA",
            "category": "computer-science",
            "evidence": "Strong DSA knowledge"
        },

        {
            "skill": "Docker",
            "category": "devops",
            "evidence": "Docker containerization"
        }
    ]

    result = normalize_skills(
        test_skills
    )

    print("\nNORMALIZATION TEST")
    print("=" * 50)

    for skill in result:

        print(
            f"\n{skill['skill']}"
        )

        print(
            f"Category: {skill['category']}"
        )

        print(
            f"Evidence: {skill['evidence']}"
        )