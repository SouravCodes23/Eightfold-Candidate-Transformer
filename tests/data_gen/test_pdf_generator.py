"""
Test the complete PDF generation pipeline.
"""
from pathlib import Path
import pandas as pd


from src.resume_generator.content_generator import (
    ResumeContentGenerator,
)
from src.resume_generator.pdf_generator import (
    PDFGenerator,
)

# ----------------------------------------------------------
# Load recruiter dataset
# ----------------------------------------------------------

csv_path = (
    Path("data")
    / "input"
    / "recruiter.csv"
)

df = pd.read_csv(csv_path)

print("=" * 80)
print("Recruiter Dataset Loaded")
print("=" * 80)

print(f"Total Candidates : {len(df)}")

# ----------------------------------------------------------
# Generate Resume
# ----------------------------------------------------------

content_generator = ResumeContentGenerator()

resume = content_generator.generate_resume(
    df.iloc[0]
)

# ----------------------------------------------------------
# Generate PDF
# ----------------------------------------------------------

pdf_generator = PDFGenerator()

pdf_path = pdf_generator.generate_pdf(
    resume
)

print("\n" + "=" * 80)
print("PDF GENERATED SUCCESSFULLY")
print("=" * 80)

print(pdf_path)