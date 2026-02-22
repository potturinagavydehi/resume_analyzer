from src.resume_parser import read_resume
from src.skill_extractor import extract_skills
from src.matcher import match_jobs
import pandas as pd
import os


def load_jobs(jobs_path):
    if not os.path.exists(jobs_path):
        print("Error: jobs.csv file not found.")
        return None
    return pd.read_csv(jobs_path)


def get_resume_skills():
    print("Choose input method:")
    print("1. Load from resume file")
    print("2. Enter skills manually")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        resume_path = "data/resumes/sample_resume.txt"

        if not os.path.exists(resume_path):
            print("Error: Resume file not found.")
            return None

        resume_text = read_resume(resume_path)
        return extract_skills(resume_text)

    elif choice == "2":
        user_input = input("Enter your skills separated by commas: ")
        return set(skill.strip().lower() for skill in user_input.split(","))

    else:
        print("Invalid choice.")
        return None


def display_results(results):
    if not results:
        print("No matching jobs found.")
        return

    print("\n" + "=" * 50)
    print(" Resume Job Matching Results ")
    print("=" * 50)

    # Show top 5 only
    for i, (title, score, matched, missing) in enumerate(results[:5], 1):
        print(f"\n{i}. {title}")
        print(f"   Match Score : {score:.2f}%")
        print(f"   Matched     : {', '.join(matched) if matched else 'None'}")
        print(f"   Missing     : {', '.join(missing) if missing else 'None'}")


def main():
    jobs_path = "data/jobs.csv"

    resume_skills = get_resume_skills()
    if not resume_skills:
        return

    jobs_df = load_jobs(jobs_path)
    if jobs_df is None:
        return

    results = match_jobs(resume_skills, jobs_df)

    # Ensure sorting (highest score first)
    results.sort(key=lambda x: x[1], reverse=True)

    display_results(results)


if __name__ == "__main__":
    main()