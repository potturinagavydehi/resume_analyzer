def match_jobs(resume_skills, jobs_df):
    results = []

    for _, row in jobs_df.iterrows():
        job_title = row["title"]

        # Ensure it's treated as string then split by comma
        skills_str = str(row["skills"])
        job_skills = set(
            skill.strip().lower()
            for skill in skills_str.split(",")
        )

        matched = resume_skills.intersection(job_skills)
        missing = job_skills - resume_skills

        score = (len(matched) / len(job_skills)) * 100 if job_skills else 0

        results.append((job_title, score, list(matched), list(missing)))

    return results