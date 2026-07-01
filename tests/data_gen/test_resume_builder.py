import pandas as pd

from src.resume_generator.content_generator import (
    ResumeContentGenerator,
)

# ----------------------------------------------------
# Load recruiter dataset
# ----------------------------------------------------

df = pd.read_csv("data/input/recruiter.csv")

print("=" * 90)
print("Recruiter Dataset Loaded")
print("=" * 90)

print(f"Total Candidates : {len(df)}")

# ----------------------------------------------------
# Select first candidate
# ----------------------------------------------------

candidate = df.iloc[0]

# ----------------------------------------------------
# Generate Resume
# ----------------------------------------------------

generator = ResumeContentGenerator()

resume = generator.generate_resume(candidate)

# ----------------------------------------------------
# Print Resume Object
# ----------------------------------------------------

print("\n")
print("=" * 90)
print("GENERATED RESUME")
print("=" * 90)

print(resume)

# ----------------------------------------------------
# Validation
# ----------------------------------------------------

print("\n")
print("=" * 90)
print("VALIDATION")
print("=" * 90)

print("Complete Resume :", resume.is_complete())

print("Total Skills :", resume.total_skills())

print("Total Experience :", resume.total_experience_points())

print("Total Projects :", resume.total_projects())

print("Total Certifications :", resume.total_certifications())

print("Total Achievements :", resume.total_achievements())

print("Education Entries :", resume.total_education_entries())

# ----------------------------------------------------
# Dictionary Export
# ----------------------------------------------------

print("\n")
print("=" * 90)
print("DICTIONARY")
print("=" * 90)

resume_dict = resume.to_dict()

for key, value in resume_dict.items():
    print(f"{key}: {value}")