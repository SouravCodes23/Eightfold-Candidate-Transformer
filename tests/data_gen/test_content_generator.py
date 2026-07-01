from src.resume_generator.content_generator import ResumeContentGenerator

generator = ResumeContentGenerator()

candidates = [
    ("Data Scientist", "Microsoft"),
    ("Cloud Engineer", "Amazon"),
    ("Backend Developer", "Google"),
    ("Machine Learning Engineer", "NVIDIA"),
]

for title, company in candidates:

    print("=" * 90)
    print(f"ROLE: {title}")
    print("=" * 90)

    print("\nPROFESSIONAL SUMMARY")
    print("-" * 90)
    print(generator.generate_summary_preview(title, company))

    print("\nTECHNICAL SKILLS")
    print("-" * 90)
    for skill in generator.generate_skill_preview(title):
        print(f"• {skill}")

    print("\nWORK EXPERIENCE")
    print("-" * 90)
    for experience in generator.generate_experience_preview(title):
        print(f"• {experience}")

    print("\nPROJECTS")
    print("-" * 90)
    for project in generator.generate_project_preview(title):
        print(f"• {project}")

    print("\nEDUCATION")
    print("-" * 90)
    for line in generator.generate_education_preview():
        print(line)

    print("\nCERTIFICATIONS")
    print("-" * 90)
    for certification in generator.generate_certification_preview(title):
        print(f"• {certification}")

    print("\nACHIEVEMENTS")
    print("-" * 90)

    for achievement in generator.generate_achievement_preview():
        print(f"• {achievement}")

    print("\n")