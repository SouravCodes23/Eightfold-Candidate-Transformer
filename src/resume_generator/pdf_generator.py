"""
pdf_generator.py

Generate ATS-friendly PDF resumes from Resume objects.
"""

from __future__ import annotations

import logging
from pathlib import Path

from reportlab.lib import colors

from reportlab.lib.enums import (
    TA_CENTER,
    TA_LEFT,
)

from reportlab.lib.pagesizes import LETTER

from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)

from reportlab.platypus import (
    Flowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

from src.resume_generator.models import Resume

# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(__name__)


class PDFGenerator:
    """
    Generates ATS-friendly PDF resumes.
    """

    def __init__(
        self,
        output_directory: str = "data/output/resumes",
    ) -> None:
        """
        Initialize the PDF generator.

        Args:
            output_directory:
                Directory where generated PDF resumes
                will be stored.
        """

        self.output_directory = Path(
            output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        logger.info(
            "PDF Generator initialized."
        )

        self._initialize_styles()

    # ======================================================
    # Private Helpers
    # ======================================================

    def _initialize_styles(self) -> None:
        """
        Create reusable paragraph styles.
        """

        styles = getSampleStyleSheet()

        self.title_style = ParagraphStyle(
            name="ResumeTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            alignment=TA_CENTER,
            spaceAfter=12,
        )

        self.heading_style = ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            textColor=colors.darkblue,
            spaceBefore=10,
            spaceAfter=6,
        )

        self.body_style = ParagraphStyle(
            name="BodyText",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            alignment=TA_LEFT,
        )

        self.contact_style = ParagraphStyle(
            name="ContactInfo",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            alignment=TA_CENTER,
            spaceAfter=12,
        )

        logger.info("PDF styles initialized.")

    # ======================================================
    # Header
    # ======================================================

    def _generate_header(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the resume header.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                resume.full_name.strip(),
                self.title_style,
            )
        )

        story.append(
            Paragraph(
                resume.title,
                self.contact_style,
            )
        )

        contact = (
            f"{resume.email} | "
            f"{resume.phone} | "
            f"{resume.location}"
        )

        story.append(
            Paragraph(
                contact,
                self.contact_style,
            )
        )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Professional Summary
    # ======================================================

    def _generate_summary(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Professional Summary section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "PROFESSIONAL SUMMARY",
                self.heading_style,
            )
        )

        story.append(
            Paragraph(
                resume.summary,
                self.body_style,
            )
        )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Technical Skills
    # ======================================================

    def _generate_skills(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Technical Skills section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "TECHNICAL SKILLS",
                self.heading_style,
            )
        )

        for skill in resume.skills:

            story.append(
                Paragraph(
                    f"• {skill}",
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Work Experience
    # ======================================================

    def _generate_experience(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Work Experience section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "WORK EXPERIENCE",
                self.heading_style,
            )
        )

        for experience in resume.experience:

            story.append(
                Paragraph(
                    f"• {experience}",
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Projects
    # ======================================================

    def _generate_projects(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Projects section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "PROJECTS",
                self.heading_style,
            )
        )

        for project in resume.projects:

            story.append(
                Paragraph(
                    f"• {project}",
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Education
    # ======================================================

    def _generate_education(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Education section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "EDUCATION",
                self.heading_style,
            )
        )

        for education in resume.education:

            story.append(
                Paragraph(
                    education,
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Certifications
    # ======================================================

    def _generate_certifications(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Certifications section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "CERTIFICATIONS",
                self.heading_style,
            )
        )

        for certification in resume.certifications:

            story.append(
                Paragraph(
                    f"• {certification}",
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Achievements
    # ======================================================

    def _generate_achievements(
        self,
        resume: Resume,
        story: list,
    ) -> None:
        """
        Generate the Achievements section.

        Args:
            resume:
                Resume object.

            story:
                PDF content list.
        """

        story.append(
            Paragraph(
                "ACHIEVEMENTS",
                self.heading_style,
            )
        )

        for achievement in resume.achievements:

            story.append(
                Paragraph(
                    f"• {achievement}",
                    self.body_style,
                )
            )

        story.append(
            Spacer(
                1,
                12,
            )
        )

    # ======================================================
    # Public API
    # ======================================================

    def generate_pdf(
        self,
        resume: Resume,
    ) -> Path:
        """
        Generate a PDF resume.

        Args:
            resume:
                Resume object.

        Returns:
            Path to the generated PDF.
        """

        pdf_path = (
            self.output_directory
            / f"{resume.candidate_id}.pdf"
        )

        document = SimpleDocTemplate(
            str(pdf_path),
            pagesize=LETTER,
        )

        story: list[Flowable] = []

        self._generate_header(
            resume,
            story,
        )
        self._generate_summary(
            resume,
            story,
        )
        self._generate_skills(
            resume,
            story,
        )
        self._generate_experience(
            resume,
            story,
        )
        self._generate_projects(
            resume,
            story,
        )
        self._generate_education(
            resume,
            story,
        )
        self._generate_certifications(
            resume,
            story,
        )
        self._generate_achievements(
            resume,
            story,
        )

        # ==================================================
        # Build PDF
        # ==================================================

        document.build(story)

        logger.info(
            "Generated PDF: %s",
            pdf_path,
        )

        return pdf_path