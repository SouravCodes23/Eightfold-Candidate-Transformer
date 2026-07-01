# Eightfold AI Candidate Data Transformer

A production-grade, highly-configurable **AI-Powered Candidate Data Transformation Pipeline** written in Python. It ingests multi-source candidate inputs (structured recruiter CSV exports and unstructured PDF/TXT resumes), normalizes data fields, resolves entities (merging/deduplication), tracks granular field-level provenance with confidence scores, and projects schema-validated JSON profiles based on runtime client schemas.

This repository implements the requirements for the **Eightfold Engineering Intern Assignment**.

---

## 🚀 Key Features

1. **Multi-Source Ingestion**:
   - **Structured Source**: Recruiter candidate CSV export table.
   - **Unstructured Source**: Candidate resumes in PDF or TXT formats.
2. **Standardized Field Normalization**:
   - Phone numbers formatted to standard **E.164** via Google's `phonenumbers` library.
   - Experience and education dates formatted to **YYYY-MM** via `python-dateutil`.
   - Country names mapped to **ISO-3166-1 alpha-2** standard.
   - Skill names matched to a **Canonical Vocabulary** using a configurable synonym dictionary.
3. **Deterministic Entity Resolution & Merging**:
   - Group records by primary ID (`candidate_id`) or contact details.
   - Deterministic conflict resolution prioritizing structured CSV metadata over parsed unstructured resumes for core demographic fields.
   - Aggregation of array-based achievements (skills, projects, experiences).
4. **Field Lineage & Auditing**:
   - Granular provenance records attached to every consolidated field.
   - Source file tracking, extraction method logging, and field confidence scoring.
   - Candidate-level overall confidence score using weighted field scoring.
5. **Config-Driven Schema Projection**:
   - A runtime JSON schema config reshapes output JSON fields dynamically without modifying code.
   - Resolves custom nested fields via dot-notation and array syntax (`emails[0]`, `skills[].name`).
   - Configurable missing-value policies: `null` padding, key `omit`, or abort validation with `error`.
6. **Execution Interfaces**:
   - **CLI**: Standard command-line tool with execution statistics.
   - **Flask UI**: Side-by-side comparison of Canonical profiles and Projected schemas.

---

## 🛠️ Folder Structure

```text
Eightfold-Candidate-Transformer/
├── data/
│   ├── input/
│   │   ├── recruiter.csv          # Structured recruiter dataset
│   │   └── resumes/               # PDF resumes (C0001.pdf - C0020.pdf)
│   ├── configs/
│   │   ├── default_config.json    # Default schema configuration
│   │   └── custom_config.json     # Custom subset/rename projection config
│   └── output/
│       ├── canonical_profiles.json # Fully merged canonical candidate profiles
│       └── projected_profiles.json # Reshaped profiles matching custom config
├── src/
│   ├── __init__.py
│   ├── main.py                    # Typer CLI entrypoint
│   ├── app.py                     # Web UI Flask application
│   ├── config.py                  # Synonym dictionaries, ISO codes, weights
│   ├── input_manager.py           # Ingestion manager & source classifier
│   ├── models/
│   │   ├── __init__.py
│   │   └── candidate.py           # Pydantic data schemas
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── base.py                # BaseParser ABC
│   │   ├── csv_parser.py          # Tabular CSV mapper
│   │   └── resume_parser.py       # PDF/TXT resume parser
│   ├── normalizers/
│   │   ├── __init__.py
│   │   ├── phone_normalizer.py    # E.164 phone normalizer
│   │   ├── date_normalizer.py     # YYYY-MM date normalizer
│   │   ├── location_normalizer.py # ISO-3166-1 location mapper
│   │   └── skill_normalizer.py    # Canonical skill resolver
│   ├── merge_engine.py            # Deduplication & conflict resolution
│   ├── confidence_engine.py       # Audit logging & score calculations
│   ├── projection_engine.py       # Dot-notation schema projection
│   ├── schema_validator.py        # Projected output validator
│   └── templates/
│       └── index.html             # Web UI HTML template
├── scripts/
│   ├── generate_recruiter_dataset.py
│   ├── generate_resume_dataset.py
│   └── generate_design_doc.py     # Programmatic PDF Design Document generator
├── tests/
│   ├── conftest.py
│   ├── test_normalizers.py
│   ├── test_parsers.py
│   ├── test_merge.py
│   ├── test_confidence.py
│   ├── test_projection.py
│   └── test_pipeline.py           # End-to-end integration test
├── Sourav_Kumar_Parida_Eightfold.pdf # One-page Technical Design Doc PDF
├── requirements.txt               # Project dependencies
└── README.md                      # Instructions & Documentation
```

---

## ⚙️ Setup & Execution

### 1. Install Dependencies
Initialize a virtual environment and install requirements:
```bash
python -m venv venv
# On Windows
.\venv\Scripts\activate
# On Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Generate PDF Design Document
Create the required technical overview design PDF:
```bash
python scripts/generate_design_doc.py
```

### 3. Run the CLI Pipeline
Executes the candidate transformer pipeline on the structured CSV and resume folder:
```bash
python src/main.py --csv data/input/recruiter.csv --resumes data/input/resumes --config data/configs/default_config.json --output data/output
```
To use a custom projection config (e.g. to filter/rename fields):
```bash
python src/main.py --config data/configs/custom_config.json
```

### 4. Run the Web application
Launch the interactive web server:
```bash
python src/app.py
```
Open `http://127.0.0.1:5000` in your web browser. You can edit the JSON projection schema on-the-fly, trigger the pipeline, and view outputs side-by-side.

---

## 🧪 Running Tests
Verify normalizations, parsers, merging, confidence calculations, and custom schema projection with pytest:
```bash
pytest tests/ -v
```

---

## 📐 Design Philosophy & Technical Choices

- **Deterministic Resolution**: The system uses a strict priority model for conflicting scalar fields. A recruiter CSV export is prioritized over resumes because unstructured parsers are prone to regex/OCR misalignment.
- **Pydantic Schema Layer**: Employs Pydantic for validation, serialization, and typing, ensuring data shape integrity at every boundary.
- **Explainability (Provenance)**: Downstream rankers and recommendation systems need to audit data sources. Storing the origin file, extraction method, and timestamp alongside confidence scores satisfies this auditability requirement.
- **Graceful Degradation (Robustness)**: Malformed source rows, invalid data types, or missing sections do not halt execution. Corrupt candidates are logged, and healthy properties are normalized to the final output.
