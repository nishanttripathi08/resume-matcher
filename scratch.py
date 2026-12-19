from app.parser import split_lines
from app.scoring import semantic_score

with open("tests/sample/job.txt") as f:
    job = f.read()
with open("tests/sample/resume.txt") as f:
    resume = f.read()

job_lines = split_lines(job)
resume_lines = split_lines(resume)
print(len(job_lines), len(resume_lines))
print(semantic_score(job_lines, resume_lines))

from app.scoring import model
from sentence_transformers import util

job_vec = model.encode(job_lines, convert_to_tensor=True)
resume_vec = model.encode(resume_lines, convert_to_tensor=True)
grid = util.cos_sim(job_vec, resume_vec)

best = grid.max(dim=1)   # best.values = scores, best.indices = winning resume line

for i, job_line in enumerate(job_lines):
    score = best.values[i].item()
    match = resume_lines[best.indices[i].item()]
    print(f"{score:.2f} | {job_line} -> {match}")