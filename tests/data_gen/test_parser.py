from pathlib import Path

from src.resume_generator.parser import ResumeParser

parser = ResumeParser()

pdf_path = (
    Path("data")
    / "output"
    / "resumes"
    / "C0001.pdf"
)

text = parser._extract_text(
    pdf_path,
)

cleaned_text = parser._clean_text(
    text,
)

sections = parser._split_sections(
    cleaned_text
)

print("=" * 80)
print("DETECTED SECTIONS")
print("=" * 80)

for section_name, section_content in sections.items():

    print(f"\n[{section_name.upper()}]")
    print("-" * 60)

    print(section_content)

print("\n")
print("=" * 80)
print("PARSED HEADER")
print("=" * 80)

header = parser._parse_header(
    sections["header"]
)

for key, value in header.items():

    print(f"{key:20}: {value}")

print("\n")
print("=" * 80)
print("PARSED SUMMARY")
print("=" * 80)

summary = parser._parse_summary(
    sections["summary"]
)

print(summary)

print("\n")
print("=" * 80)
print("PARSED SKILLS")
print("=" * 80)

skills = parser._parse_skills(
    sections["skills"]
)

for index, skill in enumerate(
    skills,
    start=1,
):
    print(f"{index:2}. {skill}")

print("\n")
print("=" * 80)
print("PARSED EXPERIENCE")
print("=" * 80)

experience = parser._parse_experience(
    sections["experience"]
)

for index, bullet in enumerate(
    experience,
    start=1,
):
    print(f"{index:2}. {bullet}")

print("\n")
print("=" * 80)
print("PARSED PROJECTS")
print("=" * 80)

projects = parser._parse_projects(
    sections["projects"]
)

for index, project in enumerate(
    projects,
    start=1,
):
    print(f"{index:2}. {project}")

print("\n")
print("=" * 80)
print("PARSED EDUCATION")
print("=" * 80)

education = parser._parse_education(
    sections["education"]
)

for key, value in education.items():
    print(f"{key:18}: {value}")

print("\n")
print("=" * 80)
print("PARSED CERTIFICATIONS")
print("=" * 80)

certifications = parser._parse_certifications(
    sections["certifications"]
)

for index, certification in enumerate(
    certifications,
    start=1,
):
    print(f"{index:2}. {certification}")

print("\n")
print("=" * 80)
print("PARSED ACHIEVEMENTS")
print("=" * 80)

achievements = parser._parse_achievements(
    sections["achievements"]
)

for index, achievement in enumerate(
    achievements,
    start=1,
):
    print(f"{index:2}. {achievement}")

