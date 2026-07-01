"""
constants.py

Central knowledge base used by the Resume Generator.

This module stores reusable data such as technical skills,
companies, universities, certifications, projects, and
professional summaries.

Every other resume generation module imports data from here
instead of hardcoding values.
"""

from typing import Final

# ==========================================================
# PROGRAMMING LANGUAGES
# ==========================================================

PROGRAMMING_LANGUAGES: Final[list[str]] = [
    "Python",
    "Java",
    "C++",
    "C",
    "JavaScript",
    "TypeScript",
    "Go",
    "Rust",
    "R",
    "SQL",
    "Scala",
    "Kotlin",
    "Swift",
    "PHP",
    "MATLAB",
]

# ==========================================================
# DATA ANALYSIS SKILLS
# ==========================================================

DATA_ANALYSIS_SKILLS: Final[list[str]] = [
    "Pandas",
    "NumPy",
    "Data Cleaning",
    "Data Wrangling",
    "Feature Engineering",
    "Statistical Analysis",
    "Exploratory Data Analysis",
    "Data Visualization",
    "Excel",
    "Power Query",
    "ETL Pipelines",
    "Data Validation",
    "Data Normalization",
    "Data Quality Assessment",
    "Data Preprocessing",
]

# ==========================================================
# MACHINE LEARNING SKILLS
# ==========================================================

MACHINE_LEARNING_SKILLS: Final[list[str]] = [
    "Scikit-learn",
    "XGBoost",
    "LightGBM",
    "CatBoost",
    "Random Forest",
    "Decision Trees",
    "Support Vector Machines",
    "K-Nearest Neighbors",
    "Naive Bayes",
    "Logistic Regression",
    "Linear Regression",
    "Clustering",
    "Classification",
    "Regression",
    "Model Evaluation",
    "Hyperparameter Tuning",
    "Cross Validation",
    "Feature Selection",
    "Model Deployment",
    "Ensemble Learning",
]

# ==========================================================
# DEEP LEARNING SKILLS
# ==========================================================

DEEP_LEARNING_SKILLS: Final[list[str]] = [
    "TensorFlow",
    "Keras",
    "PyTorch",
    "CNN",
    "RNN",
    "LSTM",
    "GRU",
    "Transfer Learning",
    "Computer Vision",
    "Image Classification",
    "Object Detection",
    "Image Segmentation",
    "OCR",
    "Attention Mechanisms",
    "Grad-CAM",
]

# ==========================================================
# GENERATIVE AI SKILLS
# ==========================================================

GENERATIVE_AI_SKILLS: Final[list[str]] = [
    "Large Language Models",
    "Prompt Engineering",
    "LangChain",
    "LangGraph",
    "RAG",
    "Vector Databases",
    "Embeddings",
    "Semantic Search",
    "OpenAI API",
    "Gemini API",
    "MCP",
    "AI Agents",
    "Function Calling",
    "Tool Calling",
    "LLM Evaluation",
]

# ==========================================================
# DATA ENGINEERING SKILLS
# ==========================================================

DATA_ENGINEERING_SKILLS: Final[list[str]] = [
    "Apache Spark",
    "PySpark",
    "Kafka",
    "Apache Airflow",
    "Hadoop",
    "Hive",
    "Delta Lake",
    "Snowflake",
    "Databricks",
    "dbt",
    "Batch Processing",
    "Streaming Pipelines",
    "Data Lakes",
    "Data Warehousing",
    "Pipeline Automation",
]

# ==========================================================
# BACKEND DEVELOPMENT SKILLS
# ==========================================================

BACKEND_SKILLS: Final[list[str]] = [
    "FastAPI",
    "Flask",
    "Django",
    "Spring Boot",
    "Express.js",
    "Node.js",
    "REST API",
    "GraphQL",
    "Microservices",
    "JWT Authentication",
    "OAuth 2.0",
    "API Development",
    "API Testing",
    "WebSockets",
    "gRPC",
]

# ==========================================================
# CLOUD SKILLS
# ==========================================================

CLOUD_SKILLS: Final[list[str]] = [
    "Amazon Web Services (AWS)",
    "Microsoft Azure",
    "Google Cloud Platform",
    "Azure AI Studio",
    "Google AI Studio",
    "Cloud Run",
    "AWS Lambda",
    "Azure Functions",
    "EC2",
    "S3",
    "Cloud Storage",
    "Cloud Monitoring",
    "IAM",
    "Cloud Deployment",
    "Serverless Computing",
]

# ==========================================================
# DATABASE SKILLS
# ==========================================================

DATABASE_SKILLS: Final[list[str]] = [
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "SQLite",
    "SQL Server",
    "Oracle Database",
    "Redis",
    "Firebase Firestore",
    "Snowflake",
    "BigQuery",
    "Database Design",
    "Database Optimization",
    "Indexing",
    "Transactions",
    "Stored Procedures",
]

# ==========================================================
# DEVOPS TOOLS
# ==========================================================

DEVOPS_TOOLS: Final[list[str]] = [
    "Docker",
    "Kubernetes",
    "Git",
    "GitHub",
    "GitHub Actions",
    "Jenkins",
    "Terraform",
    "Linux",
    "Bash Scripting",
    "CI/CD",
    "Nginx",
    "Apache",
    "Virtual Environments",
    "Poetry",
    "pip",
]

# ==========================================================
# DATA VISUALIZATION SKILLS
# ==========================================================

VISUALIZATION_SKILLS: Final[list[str]] = [
    "Power BI",
    "Tableau",
    "Matplotlib",
    "Plotly",
    "Plotly Express",
    "Dash",
    "Excel Charts",
    "Google Looker Studio",
    "Seaborn",
    "Business Intelligence",
]

# ==========================================================
# COMPANIES
# ==========================================================

COMPANIES: Final[list[str]] = [
    "Google",
    "Microsoft",
    "Amazon",
    "Apple",
    "Meta",
    "NVIDIA",
    "Oracle",
    "Adobe",
    "IBM",
    "Intel",
    "Cisco",
    "Salesforce",
    "SAP",
    "Dell Technologies",
    "Accenture",
    "Capgemini",
    "Infosys",
    "TCS",
    "Wipro",
    "HCLTech",
    "Tech Mahindra",
    "Cognizant",
    "Zoho",
    "PhonePe",
    "Flipkart",
    "Paytm",
    "Siemens",
    "Bosch",
    "Qualcomm",
    "Samsung",
]

# ==========================================================
# UNIVERSITIES
# ==========================================================

UNIVERSITIES: Final[list[str]] = [
    "SOA University",
    "IIT Delhi",
    "IIT Bombay",
    "IIT Madras",
    "IIT Kharagpur",
    "IIT Kanpur",
    "IIT Roorkee",
    "NIT Rourkela",
    "NIT Trichy",
    "NIT Surathkal",
    "BITS Pilani",
    "VIT Vellore",
    "KIIT University",
    "IIIT Hyderabad",
    "Anna University",
    "Delhi Technological University",
    "Jadavpur University",
    "Manipal Institute of Technology",
    "SRM Institute of Science and Technology",
    "PES University",
]

# ==========================================================
# DEGREES
# ==========================================================

DEGREES: Final[list[str]] = [
    "Bachelor of Technology in Computer Science",
    "Bachelor of Technology in Information Technology",
    "Bachelor of Engineering in Computer Engineering",
    "Bachelor of Technology in Data Science",
    "Master of Technology in Computer Science",
    "Master of Technology in Data Science",
    "Master of Science in Artificial Intelligence",
    "Bachelor of Science in Computer Science",
]

# ==========================================================
# PROFESSIONAL CERTIFICATIONS
# ==========================================================

CERTIFICATIONS: Final[list[str]] = [
    "Microsoft Azure AI Fundamentals (AI-900)",
    "Microsoft Azure Data Fundamentals (DP-900)",
    "Microsoft Azure Fundamentals (AZ-900)",
    "Microsoft Fabric Analytics Engineer",
    "AWS Certified Cloud Practitioner",
    "AWS Certified AI Practitioner",
    "Google AI Essentials",
    "Google Data Analytics Professional Certificate",
    "Google Cloud Digital Leader",
    "Google Associate Cloud Engineer",
    "Oracle AI Foundations Associate",
    "Oracle Java Foundations Associate",
    "IBM Data Science Professional Certificate",
    "Snowflake Hands-on Essentials",
    "Databricks Lakehouse Fundamentals",
    "Docker Foundations Professional Certificate",
    "GitHub Foundations",
    "TensorFlow Developer Certificate",
    "Cisco Python Essentials",
    "Cisco Networking Basics",
    "Microsoft Power BI Data Analyst",
    "Tableau Desktop Specialist",
    "MongoDB Associate Developer",
    "Linux Essentials",
    "Red Hat System Administration",
    "Kubernetes and Cloud Native Associate",
    "Apache Spark Fundamentals",
    "Hadoop Developer Certification",
    "DeepLearning.AI Machine Learning Specialization",
    "DeepLearning.AI Generative AI Specialization",
]

# ==========================================================
# Role-Based Certification Mapping
# ==========================================================

ROLE_CERTIFICATION_MAP: Final[dict[str, list[str]]] = {

    "Software Engineer": [
        "GitHub Foundations",
        "Docker Foundations Professional Certificate",
        "Linux Essentials",
        "Microsoft Azure Fundamentals (AZ-900)",
        "Oracle Java Foundations Associate",
    ],

    "Senior Software Engineer": [
        "GitHub Foundations",
        "Docker Foundations Professional Certificate",
        "Kubernetes and Cloud Native Associate",
        "Microsoft Azure Fundamentals (AZ-900)",
        "AWS Certified Cloud Practitioner",
    ],

    "Backend Developer": [
        "Oracle Java Foundations Associate",
        "GitHub Foundations",
        "Docker Foundations Professional Certificate",
        "Linux Essentials",
        "MongoDB Associate Developer",
    ],

    "Frontend Developer": [
        "GitHub Foundations",
        "Microsoft Azure Fundamentals (AZ-900)",
        "Google AI Essentials",
        "Docker Foundations Professional Certificate",
    ],

    "Full Stack Developer": [
        "GitHub Foundations",
        "Docker Foundations Professional Certificate",
        "Microsoft Azure Fundamentals (AZ-900)",
        "Oracle Java Foundations Associate",
        "MongoDB Associate Developer",
    ],

    "Python Developer": [
        "Cisco Python Essentials",
        "GitHub Foundations",
        "Docker Foundations Professional Certificate",
        "Linux Essentials",
        "Microsoft Azure Fundamentals (AZ-900)",
    ],

    "Data Scientist": [
        "Google Data Analytics Professional Certificate",
        "IBM Data Science Professional Certificate",
        "Microsoft Power BI Data Analyst",
        "TensorFlow Developer Certificate",
        "DeepLearning.AI Machine Learning Specialization",
    ],

    "Machine Learning Engineer": [
        "TensorFlow Developer Certificate",
        "DeepLearning.AI Machine Learning Specialization",
        "DeepLearning.AI Generative AI Specialization",
        "Microsoft Azure AI Fundamentals (AI-900)",
        "Oracle AI Foundations Associate",
    ],

    "AI Engineer": [
        "Microsoft Azure AI Fundamentals (AI-900)",
        "Google AI Essentials",
        "Oracle AI Foundations Associate",
        "DeepLearning.AI Generative AI Specialization",
        "TensorFlow Developer Certificate",
    ],

    "Data Engineer": [
        "Databricks Lakehouse Fundamentals",
        "Snowflake Hands-on Essentials",
        "Apache Spark Fundamentals",
        "Hadoop Developer Certification",
        "Microsoft Fabric Analytics Engineer",
    ],

    "Cloud Engineer": [
        "AWS Certified Cloud Practitioner",
        "Google Associate Cloud Engineer",
        "Google Cloud Digital Leader",
        "Microsoft Azure Fundamentals (AZ-900)",
        "Kubernetes and Cloud Native Associate",
    ],
}

# ==========================================================
# PROJECT LIBRARY
# ==========================================================

PROJECTS: Final[list[str]] = [
    "AI Resume Screening System",
    "Candidate Recommendation Engine",
    "Brain Tumor Detection using Deep Learning",
    "Customer Churn Prediction",
    "Sales Forecasting Dashboard",
    "Credit Risk Prediction",
    "Fraud Detection System",
    "Medical Image Classification",
    "Stock Market Forecasting",
    "Weather Prediction System",
    "Face Recognition Attendance System",
    "Document Classification Platform",
    "Resume Parser",
    "Job Recommendation Portal",
    "Hospital Management System",
    "Inventory Management System",
    "Retail Analytics Dashboard",
    "IPL Data Analytics",
    "Traffic Flow Prediction",
    "Smart Parking System",
    "Vehicle Detection System",
    "Chatbot using Large Language Models",
    "Retrieval-Augmented Generation (RAG) Assistant",
    "PDF Question Answering System",
    "Semantic Search Engine",
    "Multi-Agent AI Assistant",
    "Email Classification System",
    "Movie Recommendation System",
    "Music Recommendation System",
    "Customer Support AI Bot",
    "E-commerce Recommendation Engine",
    "Loan Approval Prediction",
    "Employee Attrition Prediction",
    "Crop Disease Detection",
    "Food Image Classification",
    "Cyber Threat Detection",
    "Fake News Detection",
    "Sentiment Analysis Platform",
    "OCR Document Digitization",
    "Warehouse Automation Dashboard",
]

# ==========================================================
# Role-Based Project Mapping
# ==========================================================

ROLE_PROJECT_MAP: Final[dict[str, list[str]]] = {

    "Software Engineer": [
        "Task Management System",
        "Inventory Management System",
        "Hospital Management System",
        "Employee Management Portal",
        "Document Management System",
        "E-commerce Recommendation Engine",
    ],

    "Senior Software Engineer": [
        "Microservices Migration Platform",
        "Enterprise Resource Planning System",
        "Scalable Payment Gateway",
        "Cloud-Native Order Processing System",
        "High Availability Monitoring Dashboard",
    ],

    "Backend Developer": [
        "Authentication & Authorization Service",
        "REST API for E-commerce Platform",
        "Inventory Management Backend",
        "Payment Gateway Integration",
        "Blog Management API",
        "Customer Support Backend",
    ],

    "Frontend Developer": [
        "Interactive Analytics Dashboard",
        "E-commerce Web Portal",
        "Learning Management System UI",
        "Healthcare Appointment Portal",
        "Real-Time Chat Application",
    ],

    "Full Stack Developer": [
        "Hospital Management System",
        "Job Recommendation Portal",
        "AI Resume Screening System",
        "Inventory Management System",
        "Customer Relationship Management System",
    ],

    "Data Scientist": [
        "Customer Churn Prediction",
        "Fraud Detection System",
        "Sales Forecasting Dashboard",
        "Credit Risk Prediction",
        "Retail Analytics Dashboard",
        "Sentiment Analysis Platform",
        "Employee Attrition Prediction",
    ],

    "Machine Learning Engineer": [
        "Brain Tumor Detection using Deep Learning",
        "Medical Image Classification",
        "Crop Disease Detection",
        "Face Recognition Attendance System",
        "Fake News Detection",
        "Vehicle Detection System",
    ],

    "AI Engineer": [
        "Chatbot using Large Language Models",
        "Retrieval-Augmented Generation (RAG) Assistant",
        "Multi-Agent AI Assistant",
        "PDF Question Answering System",
        "Semantic Search Engine",
        "AI Resume Screening System",
    ],

    "Data Engineer": [
        "Data Lake ETL Pipeline",
        "Warehouse Automation Dashboard",
        "Real-Time Data Processing Platform",
        "Streaming Analytics Pipeline",
        "Enterprise Data Warehouse",
    ],

    "Cloud Engineer": [
        "Cloud Infrastructure Automation",
        "CI/CD Deployment Pipeline",
        "Cloud Monitoring Dashboard",
        "Kubernetes Deployment Platform",
        "Serverless Event Processing System",
    ],

    "Python Developer": [
        "Automation Workflow Platform",
        "OCR Document Digitization",
        "Email Classification System",
        "Web Scraping Framework",
        "Document Processing System",
    ],
}

# ==========================================================
# LOCATIONS
# ==========================================================

LOCATIONS: Final[list[str]] = [
    "Bengaluru, India",
    "Hyderabad, India",
    "Pune, India",
    "Chennai, India",
    "Mumbai, India",
    "Delhi, India",
    "Noida, India",
    "Gurugram, India",
    "Kolkata, India",
    "Bhubaneswar, India",
    "Seattle, USA",
    "San Francisco, USA",
    "Austin, USA",
    "New York, USA",
    "London, UK",
    "Berlin, Germany",
    "Singapore",
    "Toronto, Canada",
]

# ==========================================================
# DATA SCIENTIST EXPERIENCE BULLETS
# ==========================================================

DATA_SCIENTIST_EXPERIENCE: Final[list[str]] = [
    "Collected, cleaned, and analyzed structured and unstructured datasets.",
    "Performed exploratory data analysis (EDA) to identify trends and anomalies.",
    "Built predictive machine learning models using Scikit-learn.",
    "Applied feature engineering techniques to improve model performance.",
    "Designed classification and regression models for business problems.",
    "Validated machine learning models using cross-validation techniques.",
    "Optimized model performance through hyperparameter tuning.",
    "Developed data preprocessing pipelines for production workflows.",
    "Created dashboards using Power BI and Tableau for business reporting.",
    "Collaborated with stakeholders to translate business problems into data-driven solutions.",
    "Built customer segmentation models using clustering algorithms.",
    "Performed statistical analysis to support decision making.",
    "Created reusable Python scripts for data processing and automation.",
    "Documented model assumptions, evaluation metrics, and results.",
    "Worked in Agile teams to deliver analytics solutions."
]

# ==========================================================
# MACHINE LEARNING ENGINEER EXPERIENCE BULLETS
# ==========================================================

ML_ENGINEER_EXPERIENCE: Final[list[str]] = [
    "Designed and trained deep learning models using TensorFlow and PyTorch.",
    "Implemented CNN architectures for image classification tasks.",
    "Applied transfer learning techniques to improve model accuracy.",
    "Developed end-to-end machine learning pipelines.",
    "Optimized inference performance for deployed models.",
    "Implemented model monitoring and evaluation workflows.",
    "Built automated model retraining pipelines.",
    "Integrated machine learning models into REST APIs.",
    "Worked with computer vision datasets for object detection and image classification.",
    "Implemented Grad-CAM visualizations for explainable AI.",
    "Performed data augmentation to improve model generalization.",
    "Experimented with ensemble learning techniques.",
    "Tracked experiments using reproducible workflows.",
    "Collaborated with software engineers to deploy ML solutions.",
    "Documented machine learning architecture and evaluation results."
]

# ==========================================================
# BACKEND DEVELOPER EXPERIENCE BULLETS
# ==========================================================

BACKEND_DEVELOPER_EXPERIENCE: Final[list[str]] = [
    "Developed scalable RESTful APIs using FastAPI and Flask.",
    "Designed backend services following microservice architecture.",
    "Integrated PostgreSQL and MongoDB databases into backend systems.",
    "Implemented JWT authentication and role-based authorization.",
    "Optimized SQL queries for improved application performance.",
    "Built reusable backend modules following SOLID principles.",
    "Containerized backend applications using Docker.",
    "Collaborated with frontend developers to integrate APIs.",
    "Implemented exception handling and structured logging.",
    "Developed automated unit tests for backend services.",
    "Used Git and GitHub for version control and code reviews.",
    "Participated in Agile sprint planning and daily stand-up meetings.",
    "Documented REST API endpoints using OpenAPI and Swagger.",
    "Integrated third-party APIs into enterprise applications.",
    "Improved backend performance through caching and indexing."
]

# ==========================================================
# DATA ENGINEER EXPERIENCE BULLETS
# ==========================================================

DATA_ENGINEER_EXPERIENCE: Final[list[str]] = [
    "Built ETL pipelines to process structured and unstructured datasets.",
    "Developed scalable data ingestion pipelines using Apache Spark.",
    "Worked with PySpark for large-scale distributed data processing.",
    "Designed data warehouse schemas for analytical workloads.",
    "Implemented data validation and quality checks.",
    "Built batch data processing pipelines.",
    "Worked with Kafka for streaming data ingestion.",
    "Optimized Spark jobs for improved performance.",
    "Automated workflow scheduling using Apache Airflow.",
    "Integrated data from multiple heterogeneous sources.",
    "Performed data transformation and normalization.",
    "Worked with Delta Lake and modern data lake architectures.",
    "Maintained metadata and data lineage documentation.",
    "Collaborated with analytics teams to deliver clean datasets.",
    "Implemented monitoring for production data pipelines."
]

# ==========================================================
# CLOUD ENGINEER EXPERIENCE BULLETS
# ==========================================================

CLOUD_ENGINEER_EXPERIENCE: Final[list[str]] = [
    "Deployed applications on Microsoft Azure and AWS.",
    "Managed cloud infrastructure using Infrastructure as Code.",
    "Configured Docker containers for cloud deployment.",
    "Implemented Kubernetes orchestration for containerized services.",
    "Worked with Azure Functions and AWS Lambda.",
    "Configured IAM roles and cloud security policies.",
    "Automated cloud deployments using CI/CD pipelines.",
    "Monitored cloud infrastructure using native monitoring tools.",
    "Implemented serverless application architectures.",
    "Managed cloud storage and object lifecycle policies.",
    "Optimized cloud resource utilization and costs.",
    "Integrated cloud-based AI services into applications.",
    "Maintained cloud networking and virtual private networks.",
    "Performed cloud infrastructure troubleshooting.",
    "Documented cloud architecture and deployment workflows."
]

# ==========================================================
# FULL STACK DEVELOPER EXPERIENCE BULLETS
# ==========================================================

FULL_STACK_DEVELOPER_EXPERIENCE: Final[list[str]] = [
    "Developed responsive web applications using React and FastAPI.",
    "Designed REST APIs and integrated them with frontend applications.",
    "Built reusable UI components following modern design practices.",
    "Implemented authentication and user management features.",
    "Integrated PostgreSQL and MongoDB databases.",
    "Developed dashboards for business analytics.",
    "Worked with Docker for local development environments.",
    "Implemented responsive layouts using HTML, CSS, and JavaScript.",
    "Optimized application performance for improved user experience.",
    "Developed reusable service layers following clean architecture.",
    "Collaborated with UI/UX designers during application development.",
    "Performed frontend and backend debugging.",
    "Implemented automated testing for full-stack applications.",
    "Maintained version control using Git and GitHub.",
    "Participated in Agile software development processes."
]

# ==========================================================
# ROLE → EXPERIENCE MAPPING
# ==========================================================

ROLE_EXPERIENCE_MAP: Final[dict[str, list[str]]] = {
    "Data Scientist": DATA_SCIENTIST_EXPERIENCE,
    "Machine Learning Engineer": ML_ENGINEER_EXPERIENCE,
    "AI Engineer": ML_ENGINEER_EXPERIENCE,
    "Backend Developer": BACKEND_DEVELOPER_EXPERIENCE,
    "Cloud Engineer": CLOUD_ENGINEER_EXPERIENCE,
    "Data Engineer": DATA_ENGINEER_EXPERIENCE,
    "Full Stack Developer": FULL_STACK_DEVELOPER_EXPERIENCE,
    "Software Engineer": BACKEND_DEVELOPER_EXPERIENCE,
    "Senior Software Engineer": BACKEND_DEVELOPER_EXPERIENCE,
}

# ==========================================================
# ROLE → SKILL CATEGORY MAPPING
# ==========================================================

ROLE_SKILL_MAP: Final[dict[str, dict[str, list[str]]]] = {

    "Data Scientist": {
        "languages": PROGRAMMING_LANGUAGES,
        "analysis": DATA_ANALYSIS_SKILLS,
        "ml": MACHINE_LEARNING_SKILLS,
        "visualization": VISUALIZATION_SKILLS,
        "database": DATABASE_SKILLS,
    },

    "Machine Learning Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "ml": MACHINE_LEARNING_SKILLS,
        "deep_learning": DEEP_LEARNING_SKILLS,
        "genai": GENERATIVE_AI_SKILLS,
        "cloud": CLOUD_SKILLS,
    },

    "AI Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "deep_learning": DEEP_LEARNING_SKILLS,
        "genai": GENERATIVE_AI_SKILLS,
        "cloud": CLOUD_SKILLS,
        "backend": BACKEND_SKILLS,
    },

    "Backend Developer": {
        "languages": PROGRAMMING_LANGUAGES,
        "backend": BACKEND_SKILLS,
        "database": DATABASE_SKILLS,
        "devops": DEVOPS_TOOLS,
    },

    "Cloud Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "cloud": CLOUD_SKILLS,
        "devops": DEVOPS_TOOLS,
        "database": DATABASE_SKILLS,
    },

    "Data Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "data_engineering": DATA_ENGINEERING_SKILLS,
        "database": DATABASE_SKILLS,
        "cloud": CLOUD_SKILLS,
        "devops": DEVOPS_TOOLS,
    },

    "Full Stack Developer": {
        "languages": PROGRAMMING_LANGUAGES,
        "backend": BACKEND_SKILLS,
        "database": DATABASE_SKILLS,
        "devops": DEVOPS_TOOLS,
        "cloud": CLOUD_SKILLS,
    },

    "Software Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "backend": BACKEND_SKILLS,
        "database": DATABASE_SKILLS,
        "devops": DEVOPS_TOOLS,
    },

    "Senior Software Engineer": {
        "languages": PROGRAMMING_LANGUAGES,
        "backend": BACKEND_SKILLS,
        "database": DATABASE_SKILLS,
        "cloud": CLOUD_SKILLS,
        "devops": DEVOPS_TOOLS,
    },
}

# ==========================================================
# PROFESSIONAL SUMMARY TEMPLATES
# ==========================================================

PROFESSIONAL_SUMMARIES: Final[list[str]] = [
    "Results-driven technology professional with strong analytical, problem-solving, and communication skills, committed to delivering high-quality software solutions.",

    "Detail-oriented software professional experienced in designing scalable, reliable, and maintainable applications using modern development practices.",

    "Highly motivated engineering professional with hands-on experience building efficient software systems and collaborating within Agile development teams.",

    "Dedicated technology enthusiast with experience developing innovative solutions while continuously learning emerging tools and technologies.",

    "Passionate software engineer with a strong foundation in software development, system design, and delivering production-quality applications.",

    "Analytical professional experienced in solving complex technical problems through clean architecture, automation, and scalable software engineering principles.",

    "Collaborative engineer with experience working across cross-functional teams to design, develop, and deploy reliable software solutions.",

    "Results-oriented technology professional focused on writing clean, maintainable code and continuously improving software quality and performance.",

    "Adaptable software professional with experience applying modern engineering practices to develop scalable applications and efficient technical solutions.",

    "Proactive engineering professional with a passion for continuous learning, innovation, and building reliable technology solutions that create business value."
]

# ==========================================================
# RESUME HEADLINES
# ==========================================================

RESUME_HEADLINES: Final[list[str]] = [
    "Software Engineer",
    "Senior Software Engineer",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Backend Developer",
    "Cloud Engineer",
    "Data Engineer",
    "Python Developer",
    "Full Stack Developer",
]

# ==========================================================
# Professional Achievements
# ==========================================================

ACHIEVEMENTS: Final[list[str]] = [

    # ======================================================
    # Software Engineering
    # ======================================================

    "Improved application performance through backend optimization.",
    "Reduced manual effort by automating repetitive workflows.",
    "Built reusable software components to improve development efficiency.",
    "Delivered projects following Agile software development practices.",
    "Collaborated successfully with cross-functional engineering teams.",
    "Designed scalable REST APIs for enterprise applications.",
    "Optimized SQL queries to improve reporting performance.",
    "Implemented automated CI/CD workflows.",
    "Contributed to production deployments with minimal downtime.",
    "Successfully integrated third-party APIs into enterprise systems.",
    "Improved API response time through query optimization.",
    "Developed modular software following SOLID design principles.",
    "Implemented authentication and authorization using JWT.",
    "Containerized applications using Docker for easier deployment.",
    "Participated in code reviews to improve software quality.",
    "Maintained high unit test coverage across backend services.",
    "Resolved production issues through root cause analysis.",
    "Improved application scalability by optimizing system architecture.",

    # ======================================================
    # Data Science & Analytics
    # ======================================================

    "Developed reusable machine learning pipelines.",
    "Improved data quality through automated validation pipelines.",
    "Performed feature engineering to improve predictive model accuracy.",
    "Built interactive dashboards for business decision-making.",
    "Designed automated ETL workflows for large datasets.",
    "Reduced data processing time through pipeline optimization.",
    "Applied statistical analysis to identify business insights.",
    "Improved forecasting accuracy using machine learning models.",
    "Automated data preprocessing for large-scale analytics projects.",
    "Created data visualization dashboards using Power BI and Tableau.",

    # ======================================================
    # Machine Learning & AI
    # ======================================================

    "Improved model accuracy through hyperparameter tuning.",
    "Implemented deep learning models for image classification.",
    "Developed explainable AI visualizations using Grad-CAM.",
    "Applied transfer learning to improve deep learning performance.",
    "Built scalable inference pipelines for machine learning models.",
    "Integrated machine learning models into production APIs.",
    "Developed Retrieval-Augmented Generation (RAG) applications.",
    "Built AI-powered document understanding systems.",
    "Implemented prompt engineering techniques for Generative AI applications.",
    "Developed multi-agent AI workflows using modern LLM frameworks.",

    # ======================================================
    # Cloud & DevOps
    # ======================================================

    "Optimized cloud infrastructure costs through resource monitoring.",
    "Automated infrastructure deployment using Infrastructure as Code.",
    "Managed Kubernetes deployments for containerized applications.",
    "Configured secure cloud networking and identity management.",
    "Implemented monitoring and logging for cloud infrastructure.",
    "Designed highly available cloud deployment architectures.",
    "Automated deployment pipelines using GitHub Actions.",
    "Improved deployment reliability through CI/CD best practices.",

    # ======================================================
    # General Professional Contributions
    # ======================================================

    "Mentored junior developers during Agile sprint cycles.",
    "Prepared technical documentation for enterprise applications.",
    "Collaborated with stakeholders to deliver business requirements.",
    "Improved software maintainability through code refactoring.",
    "Worked effectively in cross-functional product teams.",
    "Delivered projects within deadlines while maintaining code quality.",
    "Actively contributed to sprint planning and technical discussions.",
    "Adopted industry best practices for software development.",
]

# ==========================================================
# GPA VALUES
# ==========================================================

GPA_VALUES: Final[list[str]] = [
    "7.2/10",
    "7.5/10",
    "7.8/10",
    "8.0/10",
    "8.2/10",
    "8.4/10",
    "8.6/10",
    "8.8/10",
    "9.0/10",
]

# ==========================================================
# EXPERIENCE YEARS
# ==========================================================

EXPERIENCE_YEARS: Final[list[str]] = [
    "1+ Years",
    "2+ Years",
    "3+ Years",
    "4+ Years",
    "5+ Years",
]

# ==========================================================
# GRADUATION YEARS
# ==========================================================

GRADUATION_YEARS: Final[list[int]] = [
    2020,
    2021,
    2022,
    2023,
    2024,
    2025,
]