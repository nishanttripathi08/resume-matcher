def keyword_score(job_skills, resume_skills):
    if job_skills:
        return round(len(job_skills & resume_skills) / len(job_skills), 2)
    return 0.0