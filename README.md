# CareerGraph AI 🚀

### Intelligent Curriculum-to-Industry Skill Gap Mapper

CareerGraph AI analyzes a student's college curriculum against a target job description and identifies the skills that are already covered, the skills that are missing, and the learning priorities required to become more industry-ready.

## 🎯 Problem

Students often complete a university curriculum without knowing how well their skills align with current industry requirements.

CareerGraph AI bridges this gap by connecting academic learning with real-world job requirements.

## 💡 Solution

The system:

1. Accepts a college curriculum
2. Accepts a target job description
3. Extracts relevant technical skills
4. Uses semantic AI to compare skills
5. Identifies matched and missing skills
6. Calculates curriculum match
7. Estimates industry readiness
8. Prioritizes skill gaps
9. Generates a recommended learning path

## 🧠 AI Approach

CareerGraph AI uses:

- Sentence Transformers
- `all-MiniLM-L6-v2`
- Semantic embeddings
- Cosine similarity
- Skill similarity thresholding

This allows the system to compare skills based on semantic similarity rather than relying only on exact keyword matching.

## 🛠️ Tech Stack

### Frontend
- React
- JavaScript
- CSS

### Backend
- Python
- FastAPI

### AI
- Sentence Transformers
- PyTorch
- Scikit-learn

## 🔄 Architecture

User
→ React Frontend
→ FastAPI Backend
→ Skill Extraction
→ Semantic Embeddings
→ Cosine Similarity
→ Skill Gap Analysis
→ Learning Recommendations
→ React Dashboard

## 🚀 Future Improvements

- Automatic skill extraction using LLMs
- Live industry job-market data
- Continuously updated skill ontology
- Personalized learning resources
- Course recommendations
- Resume analysis
- Multiple job-role comparison
- College curriculum analytics

## 🏆 Hackathon MVP

CareerGraph AI demonstrates how Generative/semantic AI can bridge the gap between academic education and industry requirements.