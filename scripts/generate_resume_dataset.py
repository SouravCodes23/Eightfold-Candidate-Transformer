"""
Resume Dataset Generator

Reads the recruiter CSV and generates realistic PDF resumes
for a subset of candidates.

Author: Sourav Kumar Parida
"""

from pathlib import Path

import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

# Input recruiter dataset
INPUT_CSV = Path("data/input/recruiter.csv")

# Output directory for generated resumes
OUTPUT_FOLDER = Path("data/input/resumes")

# ==========================================================
# Resume Generation Configuration
# ==========================================================

# Development Mode:
#   False -> Generate resumes for only NUM_RESUMES candidates.
#
# Production Mode:
#   True  -> Generate resumes for every recruiter record.
#
# This allows us to quickly test the pipeline during development
# and later scale to the complete dataset without changing the
# implementation.

GENERATE_ALL_RESUMES = False

# Number of resumes to generate when
# GENERATE_ALL_RESUMES is False.
NUM_RESUMES = 20

def load_recruiter_data(csv_path: Path) -> pd.DataFrame:
    """
    Load recruiter CSV into a pandas DataFrame.

    Args:
        csv_path: Path to recruiter.csv

    Returns:
        Pandas DataFrame containing recruiter records.
    """

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Recruiter CSV not found: {csv_path}"
        )

    df = pd.read_csv(csv_path)

    return df

def select_candidates(
    recruiter_df: pd.DataFrame,
    generate_all: bool,
    num_resumes: int,
) -> pd.DataFrame:
    """
    Select recruiter records for resume generation.

    This function isolates the candidate selection strategy
    from the rest of the resume generation pipeline.

    During development we usually generate a small number of
    resumes to speed up testing.

    During production we can generate resumes for every
    recruiter record without changing the remaining code.

    Args:
        recruiter_df:
            Complete recruiter dataset.

        generate_all:
            If True, every recruiter record will be selected.

        num_resumes:
            Number of candidates to select when
            generate_all is False.

    Returns:
        A new DataFrame containing the selected candidates.

    Raises:
        ValueError:
            If the recruiter dataset is empty.

        ValueError:
            If num_resumes is less than or equal to zero.
    """

    if recruiter_df.empty:
        raise ValueError(
            "Recruiter dataset is empty."
        )

    if generate_all:
        return recruiter_df.copy()

    if num_resumes <= 0:
        raise ValueError(
            "NUM_RESUMES must be greater than zero."
        )

    return recruiter_df.head(num_resumes).copy()



##Main Function
def main() -> None:
    """
    Main entry point for the Resume Dataset Generator.
    """

    print("=" * 60)
    print("Resume Dataset Generator")
    print("=" * 60)

    recruiter_df = load_recruiter_data(INPUT_CSV)

    print(f"Loaded {len(recruiter_df)} recruiter record(s).")

    selected_candidates = select_candidates(
        recruiter_df=recruiter_df,
        generate_all=GENERATE_ALL_RESUMES,
        num_resumes=NUM_RESUMES,
    )

    print(
        f"Selected {len(selected_candidates)} candidate(s) "
        "for resume generation."
    )

    print("\nCandidate Preview")
    print("-" * 60)

    print(
        selected_candidates[
            [
                "candidate_id",
                "full_name",
                "title",
                "current_company",
                "location",
            ]
        ].head()
    )


if __name__ == "__main__":
    main()

