import re
from scoring import keyword_score

# skills that have multiple names
ALIASES = {
    "postgres": "postgresql",
    "js": "javascript",
    "k8s": "kubernetes",
    "node": "node.js",
    "ml": "machine learning"
}

# adds all skills from skills.txt into a list for later use
def load_skills():
    skills = []
    # path for skills.txt
    path = "app/data/skills.txt"
    with open(path) as f:
        # loop through all skills and add to list
        for line in f:
            skills.append(line.lower().strip())
    return skills

def extract_skills(text):
    text = text.lower()
    found = set()
    skills = load_skills()
    for skill in skills + list(ALIASES.keys()):
        pattern = r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])"
        # add skill if found in text
        if re.search(pattern, text):
            found.add(ALIASES.get(skill, skill))
    return found

if __name__ == "__main__":
    with open("tests/sample/job.txt") as f:
        job = f.read()
    with open("tests/sample/resume.txt") as f:
        resume = f.read()

    job_skills = extract_skills(job)
    resume_skills = extract_skills(resume)
    print("Job wants:", job_skills)
    print("Resume has:", resume_skills)
    print("Matched:", job_skills & resume_skills)
    print("Missing:", job_skills - resume_skills)
    print(keyword_score(job_skills, resume_skills))