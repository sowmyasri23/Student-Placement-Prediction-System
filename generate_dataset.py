import pandas as pd
import numpy as np

np.random.seed(42)

num_students = 500

data = []

for _ in range(num_students):

    attendance = np.random.randint(50, 100)
    study_hours = np.random.randint(1, 10)
    cgpa = round(np.random.uniform(5.0, 10.0), 1)
    coding_score = np.random.randint(30, 100)
    aptitude_score = np.random.randint(30, 100)
    communication_skills = np.random.randint(1, 11)
    technical_skills = np.random.randint(1, 11)
    projects = np.random.randint(0, 6)
    internship = np.random.randint(0, 2)
    backlogs = np.random.randint(0, 6)

    placement_score = (
        attendance * 0.15 +
        study_hours * 2 +
        cgpa * 5 +
        coding_score * 0.25 +
        aptitude_score * 0.20 +
        communication_skills * 2 +
        technical_skills * 2 +
        projects * 3 +
        internship * 5 -
        backlogs * 6
    )

    placement_status = 1 if placement_score >= 85 else 0

    data.append([
        attendance,
        study_hours,
        cgpa,
        coding_score,
        aptitude_score,
        communication_skills,
        technical_skills,
        projects,
        internship,
        backlogs,
        placement_status
    ])

columns = [
    "Attendance",
    "Study_Hours",
    "CGPA",
    "Coding_Score",
    "Aptitude_Score",
    "Communication_Skills",
    "Technical_Skills",
    "Projects",
    "Internship",
    "Backlogs",
    "Placement_Status"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("data/students.csv", index=False)

print("500-row dataset created successfully!")