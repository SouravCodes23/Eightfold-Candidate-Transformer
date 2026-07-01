"""
content_generator.py

Generates realistic resume content from recruiter records.

This module is responsible for transforming structured
candidate information into a complete Resume object.
"""

from __future__ import annotations

import logging
import random

import pandas as pd

from src.resume_generator.constants import (
    ACHIEVEMENTS,
    CERTIFICATIONS,
    COMPANIES,
    DEGREES,
    GPA_VALUES,
    PROFESSIONAL_SUMMARIES,
    PROJECTS,
    ROLE_CERTIFICATION_MAP,
    ROLE_EXPERIENCE_MAP,
    ROLE_PROJECT_MAP,
    ROLE_SKILL_MAP,
    UNIVERSITIES,
)

from src.resume_generator.models import Resume

# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(__name__)


class ResumeContentGenerator:
    """
    Generates realistic resume content for candidates.
    """

    def __init__(self) -> None:
        """
        Initialize the Resume Content Generator.
        """

        logger.info("Resume Content Generator initialized.")

    # ======================================================
    # Private Helper Methods
    # ======================================================

    def _safe_sample(
        self,
        items: list[str],
        minimum: int,
        maximum: int,
    ) -> list[str]:
        """
        Randomly sample values safely.

        If the list is smaller than requested,
        return every available value.
        """

        if not items:
            return []

        sample_size = min(
            random.randint(minimum, maximum),
            len(items),
        )

        return random.sample(items, sample_size)

    def _get_role_skill_categories(
        self,
        title: str,
    ) -> dict[str, list[str]]:
        """
        Return skill categories for the given role.
        """

        return ROLE_SKILL_MAP.get(
            title,
            ROLE_SKILL_MAP["Software Engineer"],
        )

    def _get_role_experience(
        self,
        title: str,
    ) -> list[str]:
        """
        Return experience bullets for the given role.
        """

        return ROLE_EXPERIENCE_MAP.get(
            title,
            ROLE_EXPERIENCE_MAP["Software Engineer"],
        )

    def _generate_skills(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate realistic, role-aware technical skills.

        The generator prioritizes the most important skill
        categories for each job role while still adding a few
        supporting technologies.

        Args:
            title:
                Candidate job title.

        Returns:
            List of technical skills.
        """

        categories = self._get_role_skill_categories(title)

        generated_skills: list[str] = []

        # ------------------------------------------------------
        # Decide how many skills to take from each category
        # ------------------------------------------------------

        if title == "Data Scientist":

            sample_plan = {
                "languages": (2, 3),
                "analysis": (2, 3),
                "ml": (3, 4),
                "visualization": (1, 2),
                "database": (1, 2),
            }

        elif title == "Machine Learning Engineer":

            sample_plan = {
                "languages": (2, 3),
                "ml": (2, 3),
                "deep_learning": (3, 4),
                "genai": (1, 2),
                "cloud": (1, 2),
            }

        elif title == "AI Engineer":

            sample_plan = {
                "languages": (2, 3),
                "deep_learning": (2, 3),
                "genai": (3, 4),
                "backend": (1, 2),
                "cloud": (1, 2),
            }

        elif title == "Backend Developer":

            sample_plan = {
                "languages": (2, 3),
                "backend": (3, 4),
                "database": (2, 3),
                "devops": (1, 2),
            }

        elif title == "Cloud Engineer":

            sample_plan = {
                "cloud": (3, 4),
                "devops": (2, 3),
                "languages": (1, 2),
                "database": (1, 2),
            }

        elif title == "Data Engineer":

            sample_plan = {
                "data_engineering": (3, 4),
                "database": (2, 3),
                "cloud": (1, 2),
                "devops": (1, 2),
                "languages": (1, 2),
            }

        elif title == "Full Stack Developer":

            sample_plan = {
                "languages": (2, 3),
                "backend": (3, 4),
                "database": (2, 3),
                "cloud": (1, 2),
                "devops": (1, 2),
            }

        else:

            sample_plan = {
                "languages": (2, 3),
                "backend": (3, 4),
                "database": (2, 3),
                "devops": (1, 2),
            }

        # ------------------------------------------------------
        # Generate skills using the sampling plan
        # ------------------------------------------------------

        for category_name, (minimum, maximum) in sample_plan.items():

            skills = categories.get(category_name)

            if not skills:
                continue

            generated_skills.extend(
                self._safe_sample(
                    items=skills,
                    minimum=minimum,
                    maximum=maximum,
                )
            )

        # Remove duplicates while preserving order
        generated_skills = list(dict.fromkeys(generated_skills))

        # Shuffle so every resume looks different
        random.shuffle(generated_skills)

        # Keep resumes realistic
        generated_skills = generated_skills[: random.randint(8, 12)]

        return generated_skills

    # ======================================================
    # Temporary Testing Methods
    # ======================================================

    def generate_skill_preview(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate skills for testing.

        Args:
            title:
                Candidate job title.

        Returns:
            Generated skill list.
        """

        return self._generate_skills(title)
    
    def _generate_experience(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate role-specific work experience bullet points.

        Args:
            title:
                Candidate's job title.

        Returns:
            List of professional experience bullet points.
        """

        experience_pool = self._get_role_experience(title)

        experience = self._safe_sample(
            items=experience_pool,
            minimum=4,
            maximum=6,
        )

        return experience
    ##preview methods
    def generate_experience_preview(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate experience bullets for testing.

        Args:
            title:
                Candidate's job title.

        Returns:
            Generated experience bullet points.
        """

        return self._generate_experience(title)
    
    
    def _generate_summary(
            self,
            title: str,
            company: str,
            experience_years: int,
    ) -> str:
        """
        Generate a professional resume summary.
        """

        summary_template = random.choice(
        PROFESSIONAL_SUMMARIES)

        summary = (
        f"{summary_template} "
        f"Currently working as a {title} at {company} "
        f"with approximately {experience_years} "
        f"year{'s' if experience_years > 1 else ''} "
        "of professional experience. "
        "Experienced in building scalable, high-quality "
        "solutions while collaborating effectively with "
        "cross-functional teams."   
        )

        return summary    

    def generate_summary_preview(
        self,
        title: str,
        company: str,
    ) -> str:
        """
        Generate summary for testing.
        """

        return self._generate_summary(
            title,
            company,
            
        )
    ##Projects
    def _get_role_projects(
        self,
        title: str,
    ) -> list[str]:
        """
        Return project titles for the given role.

        Args:
            title:
                Candidate's current job title.

        Returns:
            List of project titles associated with the role.
        """

        return ROLE_PROJECT_MAP.get(
            title,
            ROLE_PROJECT_MAP["Software Engineer"],
        )
    
    def _generate_projects(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate realistic projects for a candidate based on
        the current job role.

        Args:
            title:
                Candidate's current job title.

        Returns:
            List of selected project titles.
        """

        project_pool = self._get_role_projects(title)

        projects = self._safe_sample(
            items=project_pool,
            minimum=2,
            maximum=4,
        )

        return projects
    
    def generate_project_preview(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate projects for testing.

        Args:
            title:
                Candidate's current job title.

        Returns:
            Generated project titles.
        """

        return self._generate_projects(title)
    
    def _generate_education(
        self,
    ) -> list[str]:
        """
        Generate realistic education details.

        Returns:
            A list containing education information.
        """

        degree = random.choice(DEGREES)

        university = random.choice(UNIVERSITIES)

        graduation_year = random.randint(2018, 2025)

        gpa = random.choice(GPA_VALUES)

        education = [
            degree,
            university,
            f"Graduation Year: {graduation_year}",
            f"CGPA/GPA: {gpa}",
        ]

        return education
    
    def generate_education_preview(
        self,
    ) -> list[str]:
        """
        Generate education information for testing.

        Returns:
            Generated education details.
        """

        return self._generate_education()
    
    #certifications 
    def _get_role_certifications(
        self,
        title: str,
    ) -> list[str]:
        """
        Return certifications for the given role.

        Args:
            title:
                Candidate's current job title.

        Returns:
            List of certifications associated with the role.
        """

        return ROLE_CERTIFICATION_MAP.get(
            title,
            ROLE_CERTIFICATION_MAP["Software Engineer"],
        )
    
    def _generate_certifications(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate role-specific certifications.

        Args:
            title:
                Candidate's current job title.

        Returns:
            List of certifications for the candidate.
        """

        certification_pool = self._get_role_certifications(
            title
        )

        certifications = self._safe_sample(
            items=certification_pool,
            minimum=1,
            maximum=3,
        )

        return certifications
    
    def generate_certification_preview(
        self,
        title: str,
    ) -> list[str]:
        """
        Generate certifications for testing.

        Args:
            title:
                Candidate's current job title.

        Returns:
            Generated certifications.
        """

        return self._generate_certifications(
            title
        )
    
    def _generate_achievements(
        self,
    ) -> list[str]:
        """
        Generate realistic professional achievements.

        Randomly selects a small set of achievement
        statements from the achievement knowledge base.

        Returns:
            List of professional achievements.
        """

        achievements = self._safe_sample(
            items=ACHIEVEMENTS,
            minimum=2,
            maximum=4,
        )

        return achievements
    
    def generate_achievement_preview(
        self,
    ) -> list[str]:
        """
        Generate achievements for testing.

        Returns:
            Generated achievement statements.
        """

        return self._generate_achievements()
    
    # ======================================================
    # Resume Builder
    # ======================================================

    def generate_resume(
        self,
        recruiter_record: pd.Series,
    ) -> Resume:
        """
        Generate a complete Resume object from a recruiter record.

        Args:
            recruiter_record:
                One row from recruiter.csv.

        Returns:
            Fully populated Resume object.
        """

        # ==================================================
        # Extract Candidate Information
        # ==================================================

        candidate_id = str(recruiter_record["candidate_id"]).strip()

        full_name = str(recruiter_record["full_name"]).strip()

        email = str(recruiter_record["email"]).strip()

        phone = str(recruiter_record["phone"]).strip()

        current_company = str(recruiter_record["current_company"]).strip()

        title = str(recruiter_record["title"]).strip()

        location = str(recruiter_record["location"]).strip()

        source = str(recruiter_record["source"]).strip()

        # Generated fields
        headline = title

        experience_years = random.randint(1, 8)

        # ==================================================
        # Generate Resume Sections
        # ==================================================

        summary = self._generate_summary(
            title=title,
            company=current_company,
            experience_years=experience_years,
        )

        skills = self._generate_skills(
            title=title,
        )

        experience = self._generate_experience(
            title=title,
        )

        projects = self._generate_projects(
            title=title,
        )

        education = self._generate_education()

        certifications = self._generate_certifications(
            title=title,
        )

        achievements = self._generate_achievements()

        # ==================================================
        # Build Resume Object
        # ==================================================

        resume = Resume(
            candidate_id=candidate_id,
            full_name=full_name,
            title=title,
            headline=headline,
            experience_years=str(experience_years),
            email=email,
            phone=phone,
            location=location,
            current_company=current_company,
            summary=summary,
            skills=skills,
            experience=experience,
            projects=projects,
            certifications=certifications,
            achievements=achievements,
            education=education,
        )

        return resume
    
    


