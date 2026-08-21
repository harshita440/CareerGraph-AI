import re
from typing import List, Dict


# ==========================================
# KNOWN SKILLS
# ==========================================

KNOWN_SKILLS = {

    # Programming
    "python": "Python",
    "c": "C",
    "c++": "C++",
    "java": "Java",
    "javascript": "JavaScript",
    "typescript": "TypeScript",

    # Computer Science
    "data structures": "Data Structures",
    "algorithms": "Algorithms",
    "data structures and algorithms":
        "Data Structures and Algorithms",

    "object oriented programming":
        "Object Oriented Programming",

    # Database
    "sql": "SQL",
    "database management": "Database Management",
    "database management systems":
        "Database Management",
    "relational databases":
        "Relational Databases",

    # Systems
    "operating systems": "Operating Systems",
    "computer networks": "Computer Networks",
    "linux": "Linux",

    # Web
    "html": "HTML",
    "css": "CSS",
    "react": "React",
    "node.js": "Node.js",
    "rest apis": "REST APIs",

    # AI
    "artificial intelligence": "Artificial Intelligence",
    "machine learning": "Machine Learning",
    "deep learning": "Deep Learning",
    "generative ai": "Generative AI",
    "large language models": "Large Language Models",
    "prompt engineering": "Prompt Engineering",

    # Cloud / DevOps
    "cloud computing": "Cloud Computing",
    "aws": "AWS",
    "azure": "Azure",
    "gcp": "Google Cloud",
    "docker": "Docker",
    "kubernetes": "Kubernetes",
    "ci/cd": "CI/CD",
    "devops": "DevOps",
    "terraform": "Terraform",

    # Development
    "git": "Git",
    "github": "GitHub",
    "microservices": "Microservices",
    "system design": "System Design",

    # Data
    "big data": "Big Data",
    "data engineering": "Data Engineering",
    "data warehousing": "Data Warehousing",
    "apache spark": "Apache Spark",
    "airflow": "Apache Airflow",
    "mlops": "MLOps",

    # Security
    "cyber security": "Cyber Security",
    "cybersecurity": "Cyber Security",

    # Testing
    "software testing": "Software Testing",
    "unit testing": "Unit Testing"
}


# ==========================================
# CATEGORY MAP
# ==========================================

SKILL_CATEGORIES = {

    "Python": "programming",
    "C": "programming",
    "C++": "programming",
    "Java": "programming",
    "JavaScript": "programming",
    "TypeScript": "programming",

    "Data Structures": "computer-science",
    "Algorithms": "computer-science",
    "Data Structures and Algorithms": "computer-science",
    "Object Oriented Programming": "computer-science",

    "SQL": "database",
    "Database Management": "database",
    "Relational Databases": "database",

    "Operating Systems": "systems",
    "Computer Networks": "systems",
    "Linux": "systems",

    "HTML": "web",
    "CSS": "web",
    "React": "web",
    "Node.js": "web",
    "REST APIs": "backend",

    "Artificial Intelligence": "ai",
    "Machine Learning": "ai",
    "Deep Learning": "ai",
    "Generative AI": "ai",
    "Large Language Models": "ai",
    "Prompt Engineering": "ai",

    "Cloud Computing": "cloud",
    "AWS": "cloud",
    "Azure": "cloud",
    "Google Cloud": "cloud",

    "Docker": "devops",
    "Kubernetes": "devops",
    "CI/CD": "devops",
    "DevOps": "devops",
    "Terraform": "devops",

    "Git": "developer-tools",
    "GitHub": "developer-tools",
    "Microservices": "architecture",
    "System Design": "architecture",

    "Big Data": "data",
    "Data Engineering": "data",
    "Data Warehousing": "data",
    "Apache Spark": "data",
    "Apache Airflow": "data",
    "MLOps": "ai",

    "Cyber Security": "security",

    "Software Testing": "testing",
    "Unit Testing": "testing"
}


# ==========================================
# EXTRACT SKILLS
# ==========================================

def extract_skills(text: str) -> List[Dict]:

    text_lower = text.lower()

    found_skills = {}

    for keyword, normalized_skill in KNOWN_SKILLS.items():

        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, text_lower):

            # Find surrounding context
            match = re.search(
                pattern,
                text_lower
            )

            start = max(0, match.start() - 100)
            end = min(
                len(text),
                match.end() + 150
            )

            evidence = text[start:end].strip()

            found_skills[normalized_skill] = {
                "skill": normalized_skill,
                "category": SKILL_CATEGORIES.get(
                    normalized_skill,
                    "other"
                ),
                "evidence": evidence
            }

    return list(found_skills.values())

if __name__ == "__main__":

    from document_processor import process_file

    curriculum = process_file(
        "data/sample_curriculum.txt"
    )

    skills = extract_skills(curriculum)

    print("\nSKILLS FOUND")
    print("=" * 50)

    for skill in skills:

        print(
            f"\n{skill['skill']}"
        )

        print(
            f"Category: {skill['category']}"
        )

        print(
            f"Evidence: {skill['evidence']}"
        )