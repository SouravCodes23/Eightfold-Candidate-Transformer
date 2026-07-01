from pathlib import Path
from pprint import pprint

from src.resume_generator.parser import ResumeParser

parser = ResumeParser()

pdf_path = Path(
    "data/input/resumes/C0016.pdf"
)

parsed_resume = parser.parse_resume(
    pdf_path
)

print("=" * 80)
print("PARSED RESUME OBJECT")
print("=" * 80)

pprint(parsed_resume)