from pathlib import Path
import random

import pandas as pd
from faker import Faker

# -------------------------------------------------------
# Configuration
# -------------------------------------------------------

TOTAL_RECORDS = 500

Faker.seed(42)
random.seed(42)

fake = Faker("en_US")

companies = [
    "Google",
    "Google LLC",
    "google",
    "GOOGLE",
    "Microsoft",
    "Amazon",
    "Apple",
    "Meta",
    "NVIDIA",
    "IBM",
    "Oracle",
    "Adobe",
    "Infosys",
    "TCS",
    "Accenture",
    "Capgemini",
    "Wipro",
]

job_titles = [
    "Software Engineer",
    "Senior Software Engineer",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Backend Developer",
    "Frontend Developer",
    "Data Engineer",
    "Cloud Engineer",
    "Python Developer",
    "Full Stack Developer",
]

locations = [
    "Bengaluru, India",
    "Hyderabad, India",
    "Pune, India",
    "Chennai, India",
    "Mumbai, India",
    "Delhi, India",
    "Seattle, USA",
    "Austin, USA",
    "London, UK",
    "Berlin, Germany",
]

records = []

for i in range(1, TOTAL_RECORDS + 1):

    # --------------------------
    # Name
    # --------------------------

    name = fake.name()

    # Duplicate names (10%)
    if random.random() < 0.10 and records:
        name = random.choice(records)["full_name"]

    # Extra spaces (10%)
    if random.random() < 0.10:
        name = f"  {name}  "

    # --------------------------
    # Email
    # --------------------------

    email = fake.email()

    r = random.random()

    if r < 0.05:
        email = None

    elif r < 0.08:
        email = "john@gmail"

    elif r < 0.10:
        email = "john@"

    # --------------------------
    # Phone
    # --------------------------

    phone = fake.numerify("##########")

    phone_formats = [
        phone,
        f"+91 {phone}",
        f"+91-{phone}",
        f"({phone[:5]}) {phone[5:]}",
    ]

    phone = random.choice(phone_formats)

    r = random.random()

    if r < 0.05:
        phone = None

    elif r < 0.08:
        phone = "12345"

    elif r < 0.10:
        phone = "abcdefgh"

    # --------------------------
    # Company
    # --------------------------

    company = random.choice(companies)

    # --------------------------
    # Record
    # --------------------------

    records.append(
        {
            "candidate_id": f"C{i:04}",
            "full_name": name,
            "email": email,
            "phone": phone,
            "current_company": company,
            "title": random.choice(job_titles),
            "location": random.choice(locations),
            "source": "recruiter_csv",
        }
    )

df = pd.DataFrame(records)

output = Path("data/input/recruiter.csv")
output.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output, index=False)

print("=" * 60)
print("Recruiter CSV Generated Successfully")
print(f"Total Records : {TOTAL_RECORDS}")
print(f"Output File   : {output}")
print("=" * 60)
print(df.head())

