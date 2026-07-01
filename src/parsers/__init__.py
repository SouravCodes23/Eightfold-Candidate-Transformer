"""
Parsers package.

Provides source-specific parsers that extract raw candidate
data from different file types:
    - CsvParser: recruiter CSV exports
    - ResumeParser: PDF and TXT resume files
"""

from src.parsers.csv_parser import CsvParser
from src.parsers.resume_parser import ResumeParser

__all__ = [
    "CsvParser",
    "ResumeParser",
]
