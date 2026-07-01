from pathlib import Path

from src.resume_generator.parser import ResumeParser

parser = ResumeParser()

resume_dir = Path("data/input/resumes")

pdf_files = sorted(
    resume_dir.glob("*.pdf")
)

print("=" * 80)
print("VALIDATING ALL RESUMES")
print("=" * 80)

success_count = 0

for pdf_file in pdf_files:

    try:
        parsed_resume = parser.parse_resume(
            pdf_file
        )

        # ======================================================
        # Step 8.17.1 - Validate Required Fields
        # ======================================================

        missing_fields = []

        if not parsed_resume.candidate_name:
            missing_fields.append("candidate_name")

        if not parsed_resume.title:
            missing_fields.append("title")

        if not parsed_resume.email:
            missing_fields.append("email")

        if not parsed_resume.summary:
            missing_fields.append("summary")

        # ======================================================
        # Step 8.17.2 - Verify Data Types
        # ======================================================

        assert isinstance(parsed_resume.skills, list)
        assert isinstance(parsed_resume.experience, list)
        assert isinstance(parsed_resume.projects, list)
        assert isinstance(parsed_resume.certifications, list)
        assert isinstance(parsed_resume.achievements, list)
        assert isinstance(parsed_resume.education, dict)

        # ======================================================
        # Print Result
        # ======================================================

        if not missing_fields:

            print(
                f"✅ {pdf_file.name:<12}"
                f" {parsed_resume.candidate_name}"
            )

            success_count += 1

        else:

            print(
                f"⚠️ {pdf_file.name:<12}"
                f" Missing: {', '.join(missing_fields)}"
            )
            print("-" * 60)
            print("HEADER SECTION")
            print("-" * 60)

            text = parser._extract_text(pdf_file)
            text = parser._clean_text(text)
            sections = parser._split_sections(text)

            print(sections["header"])

            print("-" * 60)

    except Exception as error:

        print(
            f"❌ {pdf_file.name:<12}"
            f" {error}"
        )

print("\n" + "=" * 80)
print(
    f"Successfully parsed "
    f"{success_count}/{len(pdf_files)} resumes."
)
print("=" * 80)