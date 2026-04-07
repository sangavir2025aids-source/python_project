from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Predefined job roles (Indian market focus)
job_roles = {
    "data analyst": "python sql excel powerbi statistics pandas numpy data visualization",
    "web developer": "html css javascript react nodejs mongodb git",
    "software developer": "java c++ python data structures algorithms oops dbms"
}

# Input
resume_text = input("Enter your resume skills: ").lower()
target_role = input("Enter target job role: ").lower()

if target_role not in job_roles:
    print("Role not found")
    exit()

job_text = job_roles[target_role]

# TF-IDF + Cosine Similarity
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform([resume_text, job_text])

similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

# Convert to percentage
match_percent = round(similarity * 100, 2)

# Skill extraction (basic split)
resume_skills = set(resume_text.split())
job_skills = set(job_text.split())

matched_skills = resume_skills.intersection(job_skills)
missing_skills = job_skills - resume_skills

# Output
print("\n--- Skill Gap Report ---")
print("Match Percentage:", match_percent, "%")

print("\nMatched Skills:")
for skill in matched_skills:
    print("-", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("-", skill)

# Learning roadmap
print("\n--- Learning Roadmap ---")
week = 1
for skill in missing_skills:
    print(f"Week {week}: Learn {skill}")
    week += 1