# Resume–Job Matching System

## Overview

The Resume–Job Matching System is a modular Python-based application that analyzes candidate skills and ranks job roles based on skill overlap.

The system extracts skills from a resume, compares them with job requirements stored in a dataset, calculates match scores, identifies missing skills, and generates ranked job recommendations.

This project demonstrates structured programming, data processing, and algorithmic scoring logic using Python.


## Technologies Used

- Python 3
- Pandas
- Set-based similarity logic
- File handling
- Modular project structure


## Project Structure

resume_analyzer/
│
├── main.py
├── data/
│ ├── jobs.csv
│ └── sample_resume.txt
│
├── src/
│ ├── resume_parser.py
│ ├── skill_extractor.py
│ └── matcher.py
│
└── README.md


## System Architecture

### 1. Resume Parser
Reads resume text from a file.

### 2. Skill Extractor
Extracts and normalizes skills using keyword matching.

### 3. Job Matcher
- Loads job data from CSV file
- Compares resume skills with required job skills
- Calculates match percentage
- Identifies missing skills
- Ranks jobs in descending order


## Matching Algorithm

The system uses set intersection for efficient skill comparison.

### Match Score Formula

Match Score = (Number of Matched Skills / Total Required Skills) × 100

### Why Set-Based Matching?

- Fast comparison
- Removes duplicate skills automatically
- Clean intersection and difference operations
- Efficient ranking of multiple job roles


## How to Run

1. Clone the repository
2. Navigate to the project folder
3. Install required dependency:

pip install pandas

4. Run the program:

python main.py

5. Choose to:
- Load resume from file
OR
- Enter skills manually


## Sample Output

1. Python Developer  
   Match Score : 75%  
   Matched : python, flask  
   Missing : docker  

2. Data Analyst  
   Match Score : 60%  
   Matched : sql  
   Missing : tableau  


## Limitations

- Keyword-based skill extraction
- No semantic understanding of synonyms
- All skills treated equally
- No NLP or machine learning integration


## Future Improvements

- NLP-based skill extraction
- TF-IDF or cosine similarity scoring
- PDF resume parsing support
- Web interface integration
- Skill weighting mechanism
- Synonym mapping for better accuracy

## Purpose of the Project

This project was developed to demonstrate practical Python skills in data handling, structured coding, and algorithmic problem-solving. It serves as a foundation for building more advanced recruitment and recommendation systems.