from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

job_lines = ["Experience developing backend services", "Knowledge of containerization"]
resume_lines = ["Built REST APIs with Flask", "Won a pie-eating contest"]

vec1 = model.encode(job_lines)
vec2 = model.encode(resume_lines)

print(util.cos_sim(vec1, vec2))