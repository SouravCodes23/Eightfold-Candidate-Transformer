"""
generate_resumes.py

Generate multiple PDF resumes from the recruiter dataset.
"""

from pathlib import Path

import pandas as pd

from src.resume_generator.content_generator import (
    ResumeContentGenerator,
)
from src.resume_generator.pdf_generator import (
    PDFGenerator,
)


# ==========================================================
# Main
# ==========================================================

def main() -> None:
    """
    Generate multiple resume PDFs.
    """

    csv_path = (
        Path("data")
        / "input"
        / "recruiter.csv"
    )

    recruiter_df = pd.read_csv(csv_path)

    print("=" * 80)
    print("Recruiter Dataset Loaded")
    print("=" * 80)
    print(
        f"Total Candidates : {len(recruiter_df)}"
    )

    content_generator = ResumeContentGenerator()

    pdf_generator = PDFGenerator()

    number_of_resumes = 20

    print("\nGenerating resumes...\n")

    for _, recruiter in recruiter_df.head(
        number_of_resumes
    ).iterrows():

        resume = content_generator.generate_resume(
            recruiter
        )

        pdf_path = pdf_generator.generate_pdf(
            resume
        )

        print(
            f"Generated: {pdf_path.name}"
        )

    print("\n" + "=" * 80)
    print(
        f"Successfully generated {number_of_resumes} resumes."
    )
    print("=" * 80)


if __name__ == "__main__":
    main()