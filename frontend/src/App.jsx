import { useState } from "react";
import "./App.css";

function App() {
  const [curriculum, setCurriculum] = useState("");
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeSkills = async () => {
    if (!curriculum || !jobDescription) {
      setError("Please enter both curriculum and job description.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          curriculum: curriculum,
          job_description: jobDescription,
        }),
      });

      if (!response.ok) {
        throw new Error("Analysis failed");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(
        "Could not connect to the backend. Make sure FastAPI is running."
      );
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <header>
        <h1>CareerGraph AI</h1>
        <p>Intelligent Curriculum-to-Industry Skill Gap Mapper</p>
      </header>

      <main>
        <section className="input-section">
          <div className="input-card">
            <h2>🎓 College Curriculum</h2>

            <textarea
              placeholder="Enter your curriculum or syllabus..."
              value={curriculum}
              onChange={(e) => setCurriculum(e.target.value)}
            />
          </div>

          <div className="input-card">
            <h2>💼 Job Description</h2>

            <textarea
              placeholder="Paste the job description here..."
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
            />
          </div>
        </section>

        <button onClick={analyzeSkills} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze Skill Gap"}
        </button>

        {error && <p className="error">{error}</p>}

        {result && (
          <section className="results">
            <h2>📊 Skill Gap Analysis</h2>

            {(() => {
              const curriculumSkills = result.curriculum_skills || [];
const jobSkills = result.job_skills || [];
const skillMatches = result.skill_matches || [];

const matchedSkills = skillMatches
  .filter((match) => match.matched_with !== null)
  .map((match) => match.job_skill);

const missingSkills = skillMatches
  .filter((match) => match.matched_with === null)
  .map((match) => match.job_skill);
              // Learning recommendations
              const learningRecommendations = {
                python:
                  "Learn Python fundamentals, OOP and DSA. Build at least one real-world Python project.",

                javascript:
                  "Strengthen JavaScript fundamentals, ES6+, async programming and DOM concepts.",

                react:
                  "Learn React components, hooks, state management and API integration. Build a complete frontend project.",

                sql:
                  "Practice SQL queries, joins, subqueries and database design. Build a project using MySQL or PostgreSQL.",

                docker:
                  "Learn Docker images, containers and Docker Compose. Containerize one of your projects.",

                aws:
                  "Learn AWS fundamentals and deploy a real project using services such as EC2, S3 or Lambda.",

                "machine learning":
                  "Study supervised and unsupervised learning and build an ML project using real-world data.",

                "deep learning":
                  "Learn neural networks and model training using PyTorch or TensorFlow. Build an image or text classification project.",

                git:
                  "Learn Git branching, merging, pull requests and GitHub workflows. Use Git consistently in your projects.",

                "data structures":
                  "Practice arrays, linked lists, trees, graphs and hashing. Solve DSA problems regularly.",

                algorithms:
                  "Study sorting, searching, graph and dynamic programming algorithms and solve implementation problems.",
              };

              // Skill priority
              const getSkillPriority = (skill) => {
                const criticalSkills = [
                  "python",
                  "java",
                  "javascript",
                  "sql",
                  "data structures",
                  "algorithms",
                ];

                const highPrioritySkills = [
                  "react",
                  "machine learning",
                  "deep learning",
                  "docker",
                  "aws",
                  "git",
                ];

                const normalizedSkill = skill.toLowerCase();

                if (criticalSkills.includes(normalizedSkill)) {
                  return "Critical";
                }

                if (highPrioritySkills.includes(normalizedSkill)) {
                  return "High";
                }

                return "Medium";
              };

              // Calculate match percentage
              const gapPercentage =
                jobSkills.length > 0
                  ? Math.round(
                      (missingSkills.length / jobSkills.length) * 100
                    )
                  : 0;

              const matchPercentage = 100 - gapPercentage;

              // Prioritize missing skills
              const priorityOrder = {
                Critical: 1,
                High: 2,
                Medium: 3,
              };

              const prioritizedSkills = [...missingSkills].sort(
                (a, b) =>
                  priorityOrder[getSkillPriority(a)] -
                  priorityOrder[getSkillPriority(b)]
              );

              return (
                <>
                  {/* Match Score */}
                  <div className="score-card">
                    <div className="score">{matchPercentage}%</div>

                    <div className="score-info">
                      <h3>Curriculum Match</h3>

                      <p>
                        Your curriculum covers {matchPercentage}% of the
                        identified job skills.
                      </p>

                      <div className="progress-bar">
                        <div
                          className="progress-fill"
                          style={{ width: `${matchPercentage}%` }}
                        ></div>
                      </div>

                      <div className="skill-stats">
                        <span>
                          ✅ {matchedSkills.length} Skills Matched
                        </span>

                        <span>
                          ❌ {missingSkills.length} Skills Missing
                        </span>

                        <span>
                          🎯 {jobSkills.length} Total Required
                        </span>
                      </div>
                    </div>
                  </div>

                  {/* Industry Readiness */}
                  <div className="readiness-card">
                    <div>
                      <h3>🏭 Industry Readiness</h3>

                      <p>
                        Based on the skills identified in the target job
                        description.
                      </p>
                    </div>

                    <div className="readiness-score">
                      <strong>{matchPercentage}%</strong>

                      <span>
                        {matchPercentage >= 80
                          ? "Industry Ready"
                          : matchPercentage >= 60
                          ? "Almost Ready"
                          : matchPercentage >= 40
                          ? "Needs Improvement"
                          : "Significant Skill Gap"}
                      </span>
                    </div>
                  </div>

                  {/* Skills */}
                  <div className="ai-analysis-card">
  <h3>🤖 AI Skill Analysis</h3>

  <p className="ai-analysis-description">
    Semantic AI compares job requirements with the skills covered
    by your curriculum.
  </p>

  {skillMatches.length > 0 ? (
    <div className="ai-matches">
      {skillMatches.map((match) => (
        <div className="ai-match" key={match.job_skill}>
          <div className="ai-match-info">
            <strong>{match.job_skill}</strong>

            {match.matched_with ? (
              <span>
                ✓ Matched with <b>{match.matched_with}</b>
              </span>
            ) : (
              <span>
                ✗ No sufficiently similar curriculum skill found
              </span>
            )}
          </div>

          <div className="similarity">
            {match.similarity}%
          </div>
        </div>
      ))}
    </div>
  ) : (
    <p>No AI skill analysis available.</p>
  )}
</div>
                  <div className="skill-grid">
                    <div className="skill-card matching">
                      <h3>🟢 Skills You Already Have</h3>

                      {matchedSkills.length > 0 ? (
                        <div className="skills">
                          {matchedSkills.map((skill) => (
                            <span key={skill}>{skill}</span>
                          ))}
                        </div>
                      ) : (
                        <p>No matching skills found.</p>
                      )}
                    </div>

                    <div className="skill-card missing">
                      <h3>🔴 Skills You Need</h3>

                      {prioritizedSkills.length > 0 ? (
                        <div className="skills">
                          {prioritizedSkills.map((skill) => (
                            <div className="missing-skill" key={skill}>
                              <span>{skill}</span>

                              <small
                                className={`priority ${getSkillPriority(
                                  skill
                                ).toLowerCase()}`}
                              >
                                {getSkillPriority(skill)}
                              </small>
                            </div>
                          ))}
                        </div>
                      ) : (
                        <p>No major skill gaps found.</p>
                      )}
                    </div>
                  </div>

                  {/* Recommended Learning Path */}
                  <div className="learning-card">
                    <h3>🚀 Recommended Learning Path</h3>

                    {prioritizedSkills.length > 0 ? (
                      <ol>
                        {prioritizedSkills.map((skill, index) => (
                          <li key={skill}>
                            <div className="learning-header">
                              <span className="learning-number">
                                {index + 1}
                              </span>

                              <strong>{skill}</strong>

                              <small
                                className={`priority ${getSkillPriority(
                                  skill
                                ).toLowerCase()}`}
                              >
                                {getSkillPriority(skill)}
                              </small>
                            </div>

                            <p>
                              {learningRecommendations[
                                skill.toLowerCase()
                              ] ||
                                `Build a practical project using ${skill} and gain hands-on experience through implementation.`}
                            </p>
                          </li>
                        ))}
                      </ol>
                    ) : (
                      <p>
                        Your curriculum already covers the major skills
                        required for this role.
                      </p>
                    )}
                  </div>
                  <div className="industry-card">
  <h3>📈 Industry Demand Insights</h3>

  <p className="industry-description">
    These skills represent the key capabilities required by the
    target job and are prioritized based on the current skill gap.
  </p>

  <div className="industry-table">
    <div className="industry-row industry-header">
      <span>Skill</span>
      <span>Priority</span>
    </div>

    {prioritizedSkills.map((skill) => (
      <div className="industry-row" key={skill}>
        <span>{skill}</span>

        <span
          className={`priority ${getSkillPriority(skill).toLowerCase()}`}
        >
          {getSkillPriority(skill)}
        </span>
      </div>
    ))}
  </div>

  <div className="industry-insight">
    <strong>💡 Career Insight</strong>

    <p>
      Your curriculum covers {matchPercentage}% of the skills
      identified for this role. Focus first on the Critical and
      High priority skills to improve your industry readiness.
    </p>
  </div>
</div>
                </>
              );
            })()}
          </section>
        )}
      </main>
    </div>
  );
}

export default App;