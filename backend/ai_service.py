from sentence_transformers import SentenceTransformer, util


SKILLS = [
    "python",
    "java",
    "c++",
    "javascript",
    "typescript",
    "react",
    "node.js",
    "express.js",
    "html",
    "css",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "firebase",
    "git",
    "github",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "google cloud",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "natural language processing",
    "computer vision",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "data structures",
    "algorithms",
    "dbms",
    "operating systems",
    "computer networks",
    "rest api",
    "rest apis",
    "api development",
    "object oriented programming",
    "oop",
    "system design",
    "microservices",
    "linux",
    "agile",
    "ci/cd",
]


# Load the AI model once when the backend starts
model = SentenceTransformer("all-MiniLM-L6-v2")


def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def semantic_match(skill1, skill2):
    embeddings = model.encode(
        [skill1, skill2],
        convert_to_tensor=True
    )

    similarity = util.cos_sim(
        embeddings[0],
        embeddings[1]
    )

    return float(similarity[0][0])


def analyze_skills(curriculum_text, job_description):

    curriculum_skills = extract_skills(curriculum_text)
    job_skills = extract_skills(job_description)

    matched_skills = []
    missing_skills = []
    skill_matches = []

    for job_skill in job_skills:

        best_similarity = 0
        best_curriculum_skill = None

        for curriculum_skill in curriculum_skills:

            similarity = semantic_match(
                job_skill,
                curriculum_skill
            )

            if similarity > best_similarity:
                best_similarity = similarity
                best_curriculum_skill = curriculum_skill

        if best_similarity >= 0.65:

            matched_skills.append(job_skill)

            skill_matches.append({
                "job_skill": job_skill,
                "matched_with": best_curriculum_skill,
                "similarity": round(best_similarity * 100)
            })

        else:

            missing_skills.append(job_skill)

            skill_matches.append({
                "job_skill": job_skill,
                "matched_with": None,
                "similarity": round(best_similarity * 100)
            })

    recommendations = [
        f"Learn {skill}" for skill in missing_skills
    ]

    return {
        "curriculum_skills": curriculum_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations,
        "skill_matches": skill_matches
    }