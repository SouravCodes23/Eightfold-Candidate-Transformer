"""
config.py

Central configuration for the Candidate Data Transformer.

Contains:
    - Skill synonym mappings for canonical normalization.
    - Country name to ISO-3166-1 alpha-2 code mappings.
    - Confidence weight definitions.
    - Default phone region.
"""

from __future__ import annotations

from typing import Final


# ==========================================================
# Skill Synonym Map
# ==========================================================
# Maps common skill variations to a single canonical name.
# This ensures "JS", "javascript", "Javascript" all become
# "JavaScript" in the output.

SKILL_SYNONYMS: Final[dict[str, str]] = {
    # JavaScript
    "js": "JavaScript",
    "javascript": "JavaScript",
    "java script": "JavaScript",
    # TypeScript
    "ts": "TypeScript",
    "typescript": "TypeScript",
    # Python
    "python3": "Python",
    "python 3": "Python",
    "py": "Python",
    # React
    "reactjs": "React",
    "react.js": "React",
    "react js": "React",
    # Node
    "nodejs": "Node.js",
    "node": "Node.js",
    "node.js": "Node.js",
    # Angular
    "angularjs": "Angular",
    "angular.js": "Angular",
    # Vue
    "vuejs": "Vue.js",
    "vue": "Vue.js",
    # Docker
    "docker container": "Docker",
    "docker containers": "Docker",
    # Kubernetes
    "k8s": "Kubernetes",
    "kube": "Kubernetes",
    # AWS
    "amazon web services": "AWS",
    "amazon aws": "AWS",
    # GCP
    "google cloud": "GCP",
    "google cloud platform": "GCP",
    # Azure
    "microsoft azure": "Azure",
    "ms azure": "Azure",
    # Databases
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "mongo": "MongoDB",
    "mongodb": "MongoDB",
    "mysql": "MySQL",
    "my sql": "MySQL",
    # ML/AI
    "ml": "Machine Learning",
    "machine learning": "Machine Learning",
    "dl": "Deep Learning",
    "deep learning": "Deep Learning",
    "ai": "Artificial Intelligence",
    "artificial intelligence": "Artificial Intelligence",
    "nlp": "Natural Language Processing",
    "natural language processing": "Natural Language Processing",
    "cv": "Computer Vision",
    "computer vision": "Computer Vision",
    # Frameworks
    "tf": "TensorFlow",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "torch": "PyTorch",
    "scikit-learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "sci-kit learn": "scikit-learn",
    # DevOps
    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "ci cd": "CI/CD",
    "git": "Git",
    "github": "GitHub",
    # Data
    "pandas": "Pandas",
    "numpy": "NumPy",
    "sql": "SQL",
    "nosql": "NoSQL",
    "spark": "Apache Spark",
    "apache spark": "Apache Spark",
    "kafka": "Apache Kafka",
    "apache kafka": "Apache Kafka",
    "hadoop": "Apache Hadoop",
    "apache hadoop": "Apache Hadoop",
    "airflow": "Apache Airflow",
    "apache airflow": "Apache Airflow",
}


# ==========================================================
# Country Code Map
# ==========================================================
# Maps country name variations to ISO-3166-1 alpha-2 codes.

COUNTRY_CODES: Final[dict[str, str]] = {
    # India
    "india": "IN",
    "in": "IN",
    "ind": "IN",
    "bharat": "IN",
    # United States
    "usa": "US",
    "us": "US",
    "united states": "US",
    "united states of america": "US",
    "america": "US",
    # United Kingdom
    "uk": "GB",
    "gb": "GB",
    "united kingdom": "GB",
    "great britain": "GB",
    "england": "GB",
    # Germany
    "germany": "DE",
    "de": "DE",
    "deutschland": "DE",
    # Canada
    "canada": "CA",
    "ca": "CA",
    # Australia
    "australia": "AU",
    "au": "AU",
    # Singapore
    "singapore": "SG",
    "sg": "SG",
    # Japan
    "japan": "JP",
    "jp": "JP",
    # France
    "france": "FR",
    "fr": "FR",
    # Netherlands
    "netherlands": "NL",
    "nl": "NL",
    "holland": "NL",
    # Ireland
    "ireland": "IE",
    "ie": "IE",
    # China
    "china": "CN",
    "cn": "CN",
    # South Korea
    "south korea": "KR",
    "korea": "KR",
    "kr": "KR",
    # UAE
    "uae": "AE",
    "united arab emirates": "AE",
}


# ==========================================================
# Default Phone Region
# ==========================================================

DEFAULT_PHONE_REGION: Final[str] = "IN"


# ==========================================================
# Confidence Weights
# ==========================================================
# Defines how much to trust each source type.

CONFIDENCE_WEIGHTS: Final[dict[str, float]] = {
    "recruiter_csv": 0.95,
    "resume_pdf": 0.80,
    "resume_txt": 0.75,
    "ats_json": 0.90,
    "unknown": 0.50,
}

# Bonus applied when a normalizer successfully validates a value
NORMALIZER_CONFIDENCE_BOOST: Final[float] = 0.05

# Field-level weights for computing overall_confidence
FIELD_WEIGHTS: Final[dict[str, float]] = {
    "full_name": 0.15,
    "emails": 0.15,
    "phones": 0.10,
    "location": 0.05,
    "headline": 0.05,
    "skills": 0.15,
    "experience": 0.15,
    "education": 0.10,
    "years_experience": 0.05,
    "links": 0.05,
}
