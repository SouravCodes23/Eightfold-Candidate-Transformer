"""
base.py

Abstract base class for all parsers in the pipeline.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from src.models.candidate import RawCandidate


class BaseParser(ABC):
    """
    Abstract base parser.

    Every parser must implement the parse() method that
    reads a file and returns a list of RawCandidate objects.
    """

    @abstractmethod
    def parse(
        self,
        file_path: Path,
    ) -> list[RawCandidate]:
        """
        Parse a file and return extracted candidates.

        Args:
            file_path:
                Path to the source file.

        Returns:
            List of RawCandidate objects extracted
            from the file.
        """
        ...
