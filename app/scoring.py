from sentence_transformers import SentenceTransformer, util

# load model now instead of every call
model = SentenceTransformer("all-MiniLM-L6-v2")

# returns what fraction of the job's skills the resume covers
# returns between 0.0 and 1.0
def keyword_score(job_skills, resume_skills):
    if job_skills:
        return round(len(job_skills & resume_skills) / len(job_skills), 2)
    return 0.00

def semantic_score(job_lines, resume_lines):
    # encode both into vectors, if neither empty
    if job_lines and resume_lines:
        job_vec = model.encode(job_lines, convert_to_tensor=True)
        resume_vec = model.encode(resume_lines, convert_to_tensor=True)
        # returns as grid
        grid = util.cos_sim(job_vec, resume_vec)
        # return average of best score from each row
        return round(grid.max(dim=1).values.mean().item(), 2)

    return 0.0

if __name__ == "__main__":
    job_lines = ["Experience developing backend services", "Knowledge of containerization"]
    resume_lines = ["Built REST APIs with Flask", "Won a pie-eating contest"]
    print(semantic_score(job_lines, resume_lines))
