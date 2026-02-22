def extract_skills(resume_text):
    skills = {
        "python", "sql", "django", "pandas",
        "numpy", "machine learning", "statistics",
        "excel", "html", "css", "javascript"
    }

    return {skill for skill in skills if skill in resume_text}