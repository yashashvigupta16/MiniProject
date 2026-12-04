"""
Consolidated Skill Vocabulary
=============================

Single source of truth for all skills recognized by the platform.
This replaces the duplicate vocabularies in skill_extractor.py and job_parser.py.

Skills are organized by category for maintainability.
Covers both technical and non-technical roles.
"""

from typing import Dict, List, Set


# -----------------------------------------------------------------------------
# Canonical Skill Definitions
# -----------------------------------------------------------------------------
# Each skill has a canonical name. Aliases are defined in skill_normalizer.py
# This list should contain the canonical names only.

# =============================================================================
# TECHNICAL / ENGINEERING SKILLS
# =============================================================================

PROGRAMMING_LANGUAGES = [
    "Python",
    "Java",
    "JavaScript",
    "TypeScript",
    "C++",
    "C#",
    "Go",
    "Rust",
    "R",
    "SQL",
    "HTML",
    "CSS",
    "Scala",
    "Kotlin",
    "Swift",
    "PHP",
    "Ruby",
    "MATLAB",
    "Perl",
    "Shell Scripting",
    "Bash",
    "PowerShell",
    "VBA",
]

ML_AI_FRAMEWORKS = [
    "Machine Learning",
    "Deep Learning",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Keras",
    "XGBoost",
    "LightGBM",
    "CatBoost",
    "Hugging Face Transformers",
    "LangChain",
    "LlamaIndex",
    "OpenCV",
    "NLTK",
    "spaCy",
    "Computer Vision",
    "Natural Language Processing",
    "Reinforcement Learning",
    "MLOps",
]

DATA_SCIENCE_TOOLS = [
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Plotly",
    "SciPy",
    "Statsmodels",
    "Jupyter",
    "JupyterLab",
    "Apache Spark",
    "Apache Hadoop",
    "Apache Kafka",
    "Apache Airflow",
    "Databricks",
    "Hive",
    "Presto",
    "Trino",
    "Dask",
    "Ray",
]

DATABASES = [
    "PostgreSQL",
    "MySQL",
    "SQLite",
    "MongoDB",
    "Redis",
    "Elasticsearch",
    "Cassandra",
    "DynamoDB",
    "BigQuery",
    "Snowflake",
    "Redshift",
    "Oracle Database",
    "SQL Server",
    "MariaDB",
    "Firebase",
    "Couchbase",
    "Neo4j",
]

CLOUD_PLATFORMS = [
    "AWS",
    "Azure",
    "Google Cloud Platform",
    "GCP",
    "IBM Cloud",
    "Oracle Cloud",
    "DigitalOcean",
    "Linode",
    "Vultr",
]

DEVOPS_TOOLS = [
    "Docker",
    "Kubernetes",
    "Git",
    "GitHub",
    "GitLab",
    "Bitbucket",
    "Jenkins",
    "GitHub Actions",
    "GitLab CI",
    "CircleCI",
    "Travis CI",
    "Terraform",
    "Ansible",
    "Chef",
    "Puppet",
    "Prometheus",
    "Grafana",
    "Datadog",
    "New Relic",
    "ELK Stack",
    "Helm",
    "ArgoCD",
    "Flux",
]

WEB_FRAMEWORKS = [
    "FastAPI",
    "Flask",
    "Django",
    "React",
    "Vue.js",
    "Next.js",
    "Node.js",
    "Express.js",
    "Spring Boot",
    ".NET Core",
    "Angular",
    "Svelte",
    "Remix",
    "Astro",
    "Nuxt.js",
    "Gatsby",
]

MOBILE_DEVELOPMENT = [
    "React Native",
    "Flutter",
    "Swift",
    "Kotlin",
    "Xamarin",
    "Ionic",
    "Android Development",
    "iOS Development",
    "Objective-C",
]

EMBEDDED_SYSTEMS = [
    "C",
    "C++",
    "Embedded Linux",
    "RTOS",
    "Microcontrollers",
    "ARM",
    "FPGA",
    "VHDL",
    "Verilog",
    "IoT",
    "MQTT",
    "Modbus",
]

SECURITY_SKILLS = [
    "Cybersecurity",
    "Network Security",
    "Application Security",
    "Penetration Testing",
    "Vulnerability Assessment",
    "SIEM",
    "Identity and Access Management",
    "OAuth",
    "SAML",
    "Zero Trust",
    "Cryptography",
    "Security Auditing",
    "Incident Response",
    "Threat Modeling",
]

# =============================================================================
# BUSINESS / MANAGEMENT SKILLS
# =============================================================================

PROJECT_MANAGEMENT = [
    "Project Management",
    "Agile",
    "Scrum",
    "Kanban",
    "Waterfall",
    "PRINCE2",
    "PMP",
    "Jira",
    "Confluence",
    "Asana",
    "Trello",
    "Monday.com",
    "Notion",
    "Risk Management",
    "Stakeholder Management",
    "Resource Planning",
    "Sprint Planning",
    "Retrospectives",
    "Product Backlog",
    "Release Management",
]

PRODUCT_MANAGEMENT = [
    "Product Management",
    "Product Strategy",
    "Product Roadmap",
    "User Research",
    "Product Discovery",
    "MVP Definition",
    "Feature Prioritization",
    "A/B Testing",
    "Product Analytics",
    "User Stories",
    "Acceptance Criteria",
    "Go-to-Market Strategy",
    "Product Launch",
    "Lifecycle Management",
    "Competitive Analysis",
    "Market Research",
    "OKRs",
    "KPIs",
]

BUSINESS_ANALYSIS = [
    "Business Analysis",
    "Requirements Gathering",
    "Process Mapping",
    "Gap Analysis",
    "Use Cases",
    "User Stories",
    "Functional Specifications",
    "Non-Functional Requirements",
    "Stakeholder Analysis",
    "Data Modeling",
    "SWOT Analysis",
    "Root Cause Analysis",
    "Cost-Benefit Analysis",
    "Feasibility Studies",
    "Business Process Improvement",
    "BPMN",
    "UML",
]

STRATEGY_OPERATIONS = [
    "Strategic Planning",
    "Business Strategy",
    "Operations Management",
    "Process Optimization",
    "Lean Six Sigma",
    "Continuous Improvement",
    "Change Management",
    "Organizational Design",
    "Performance Management",
    "KPI Development",
    "Budgeting",
    "Forecasting",
    "P&L Management",
    "Vendor Management",
    "Supply Chain Management",
    "Logistics",
    "Inventory Management",
    "Procurement",
]

# =============================================================================
# MARKETING / SALES SKILLS
# =============================================================================

DIGITAL_MARKETING = [
    "Digital Marketing",
    "SEO",
    "SEM",
    "Google Ads",
    "Facebook Ads",
    "LinkedIn Ads",
    "Content Marketing",
    "Email Marketing",
    "Marketing Automation",
    "HubSpot",
    "Marketo",
    "Pardot",
    "Mailchimp",
    "Social Media Marketing",
    "Influencer Marketing",
    "Affiliate Marketing",
    "Growth Hacking",
    "Conversion Rate Optimization",
    "Landing Page Optimization",
]

MARKETING_ANALYTICS = [
    "Marketing Analytics",
    "Google Analytics",
    "GA4",
    "Adobe Analytics",
    "Mixpanel",
    "Amplitude",
    "Attribution Modeling",
    "Customer Segmentation",
    "Cohort Analysis",
    "Funnel Analysis",
    "ROI Analysis",
    "Marketing Mix Modeling",
    "Campaign Analytics",
    "Dashboard Creation",
    "Data Visualization",
]

BRAND_COMMUNICATIONS = [
    "Brand Management",
    "Brand Strategy",
    "Copywriting",
    "Content Strategy",
    "Creative Direction",
    "Public Relations",
    "Corporate Communications",
    "Crisis Communications",
    "Internal Communications",
    "Employer Branding",
    "Event Marketing",
    "Community Management",
    "Social Media Management",
]

SALES_SKILLS = [
    "Sales",
    "B2B Sales",
    "B2C Sales",
    "Enterprise Sales",
    "SaaS Sales",
    "Solution Selling",
    "Consultative Selling",
    "SPIN Selling",
    "Challenger Sale",
    "Salesforce",
    "HubSpot CRM",
    "Pipedrive",
    "Outreach",
    "Salesloft",
    "Lead Generation",
    "Prospecting",
    "Cold Calling",
    "Pipeline Management",
    "Forecasting",
    "Negotiation",
    "Contract Negotiation",
    "Account Management",
    "Customer Success",
    "Upselling",
    "Cross-selling",
    "Churn Reduction",
]

# =============================================================================
# FINANCE / ACCOUNTING SKILLS
# =============================================================================

FINANCE_ACCOUNTING = [
    "Financial Analysis",
    "Financial Modeling",
    "Valuation",
    "DCF Modeling",
    "Comparable Company Analysis",
    "Precedent Transactions",
    "LBO Modeling",
    "Merger Modeling",
    "Budgeting",
    "Forecasting",
    "Variance Analysis",
    "FP&A",
    "Management Reporting",
    "Board Reporting",
    "Investor Relations",
]

ACCOUNTING = [
    "Accounting",
    "GAAP",
    "IFRS",
    "Financial Reporting",
    "Month-End Close",
    "Year-End Close",
    "Revenue Recognition",
    "Accounts Payable",
    "Accounts Receivable",
    "General Ledger",
    "Bank Reconciliation",
    "Fixed Assets",
    "Depreciation",
    "Tax Accounting",
    "Audit",
    "Internal Controls",
    "SOX Compliance",
    "ERP Systems",
    "NetSuite",
    "SAP",
    "Oracle Financials",
    "QuickBooks",
    "Xero",
]

INVESTMENT_BANKING = [
    "Investment Banking",
    "M&A",
    "Capital Markets",
    "Equity Research",
    "Debt Capital Markets",
    "Equity Capital Markets",
    "IPO",
    "Follow-on Offerings",
    "Private Placement",
    "Leveraged Finance",
    "Restructuring",
    "Due Diligence",
    "Pitch Books",
    "Deal Execution",
]

FINANCIAL_SERVICES = [
    "Risk Management",
    "Credit Risk",
    "Market Risk",
    "Operational Risk",
    "Regulatory Compliance",
    "Basel III",
    "CCAR",
    "Stress Testing",
    "Portfolio Management",
    "Asset Management",
    "Wealth Management",
    "Private Equity",
    "Venture Capital",
    "Hedge Funds",
    "Real Estate Finance",
    "Structured Finance",
]

# =============================================================================
# HUMAN RESOURCES / RECRUITING SKILLS
# =============================================================================

HR_RECRUITING = [
    "Talent Acquisition",
    "Recruiting",
    "Technical Recruiting",
    "Executive Search",
    "Sourcing",
    "Boolean Search",
    "LinkedIn Recruiter",
    "ATS",
    "Greenhouse",
    "Lever",
    "Workday",
    "BambooHR",
    "Interviewing",
    "Behavioral Interviewing",
    "Candidate Experience",
    "Employer Branding",
    "Diversity Recruiting",
    "University Recruiting",
    "Offer Management",
    "Onboarding",
]

HR_OPERATIONS = [
    "HR Operations",
    "HRIS",
    "Workday",
    "ADP",
    "Payroll",
    "Benefits Administration",
    "Compensation Planning",
    "Salary Benchmarking",
    "Equity Administration",
    "HR Compliance",
    "Employment Law",
    "FMLA",
    "ADA",
    "EEOC",
    "I-9 Compliance",
    "Employee Relations",
    "Performance Management",
    "Succession Planning",
    "Workforce Planning",
    "HR Analytics",
    "People Analytics",
]

LEARNING_DEVELOPMENT = [
    "Learning and Development",
    "Training Design",
    "Instructional Design",
    "E-Learning",
    "LMS",
    "Cornerstone",
    "Docebo",
    "Articulate",
    "Captivate",
    "Leadership Development",
    "Coaching",
    "Mentoring",
    "Career Development",
    "Skills Gap Analysis",
    "Training Evaluation",
    "Kirkpatrick Model",
]

# =============================================================================
# DESIGN / CREATIVE SKILLS
# =============================================================================

UI_UX_DESIGN = [
    "UI Design",
    "UX Design",
    "Product Design",
    "Interaction Design",
    "User Research",
    "Usability Testing",
    "Wireframing",
    "Prototyping",
    "Figma",
    "Sketch",
    "Adobe XD",
    "InVision",
    "Framer",
    "Principle",
    "Design Systems",
    "Design Tokens",
    "Accessibility",
    "WCAG",
    "Information Architecture",
    "User Flows",
    "Journey Mapping",
]

GRAPHIC_DESIGN = [
    "Graphic Design",
    "Adobe Photoshop",
    "Adobe Illustrator",
    "Adobe InDesign",
    "Adobe Creative Cloud",
    "Brand Identity",
    "Logo Design",
    "Typography",
    "Layout Design",
    "Print Design",
    "Packaging Design",
    "Illustration",
    "Motion Graphics",
    "After Effects",
    "Premiere Pro",
    "Video Editing",
    "Animation",
]

# =============================================================================
# OPERATIONS / SUPPLY CHAIN SKILLS
# =============================================================================

SUPPLY_CHAIN = [
    "Supply Chain Management",
    "Demand Planning",
    "Supply Planning",
    "S&OP",
    "Inventory Optimization",
    "Warehouse Management",
    "WMS",
    "Transportation Management",
    "TMS",
    "Freight Forwarding",
    "Customs Brokerage",
    "International Trade",
    "Incoterms",
    "Supplier Management",
    "Strategic Sourcing",
    "Category Management",
    "Contract Management",
    "Spend Analysis",
    "E-Procurement",
    "Ariba",
    "Coupa",
    "Jaggaer",
]

MANUFACTURING_OPERATIONS = [
    "Manufacturing",
    "Lean Manufacturing",
    "Six Sigma",
    "Kaizen",
    "5S",
    "Value Stream Mapping",
    "Root Cause Analysis",
    "Statistical Process Control",
    "Quality Management",
    "ISO 9001",
    "GMP",
    "CAPA",
    "FMEA",
    "PPAP",
    "APQP",
    "Production Planning",
    "Master Scheduling",
    "MRP",
    "ERP",
    "SAP",
    "Oracle",
    "Microsoft Dynamics",
]

# =============================================================================
# CUSTOMER SERVICE / SUPPORT SKILLS
# =============================================================================

CUSTOMER_SERVICE = [
    "Customer Service",
    "Customer Support",
    "Technical Support",
    "Help Desk",
    "ServiceNow",
    "Zendesk",
    "Freshdesk",
    "Intercom",
    "Ticket Management",
    "SLA Management",
    "Escalation Management",
    "Knowledge Base",
    "Self-Service",
    "Chat Support",
    "Phone Support",
    "Email Support",
    "Customer Satisfaction",
    "NPS",
    "CSAT",
    "First Contact Resolution",
]

CUSTOMER_SUCCESS = [
    "Customer Success",
    "Account Management",
    "Onboarding",
    "Adoption",
    "Renewal Management",
    "Expansion Revenue",
    "Health Scoring",
    "QBR",
    "Executive Business Reviews",
    "Churn Prevention",
    "Customer Advocacy",
    "Reference Management",
    "Gainsight",
    "Totango",
    "ChurnZero",
]

# =============================================================================
# LEGAL / COMPLIANCE SKILLS
# =============================================================================

LEGAL_COMPLIANCE = [
    "Legal",
    "Contract Law",
    "Corporate Law",
    "Employment Law",
    "Intellectual Property",
    "Data Privacy",
    "GDPR",
    "CCPA",
    "HIPAA",
    "SOX",
    "Regulatory Compliance",
    "Risk Assessment",
    "Policy Development",
    "Legal Research",
    "Litigation",
    "Arbitration",
    "Mediation",
    "Negotiation",
    "Due Diligence",
    "Corporate Governance",
    "Board Matters",
    "Securities Law",
]

# =============================================================================
# HEALTHCARE / LIFE SCIENCES SKILLS
# =============================================================================

HEALTHCARE = [
    "Clinical Research",
    "Clinical Trials",
    "GCP",
    "FDA Regulations",
    "Medical Writing",
    "Regulatory Affairs",
    "Pharmacovigilance",
    "Drug Safety",
    "Medical Affairs",
    "Health Economics",
    "Outcomes Research",
    "Real World Evidence",
    "Biostatistics",
    "SAS",
    "R",
    "CDISC",
    "SDTM",
    "ADaM",
    "Electronic Data Capture",
    "EDC",
    "Medidata",
    "Veeva",
]

# =============================================================================
# EDUCATION / TRAINING SKILLS
# =============================================================================

EDUCATION = [
    "Teaching",
    "Curriculum Development",
    "Instructional Design",
    "E-Learning Development",
    "LMS Administration",
    "Canvas",
    "Blackboard",
    "Moodle",
    "Assessment Design",
    "Differentiated Instruction",
    "Classroom Management",
    "Student Assessment",
    "Special Education",
    "Adult Learning",
    "Corporate Training",
    "Workshop Facilitation",
    "Public Speaking",
    "Presentation Skills",
]

# =============================================================================
# GENERAL BUSINESS / SOFT SKILLS
# =============================================================================

SOFT_SKILLS = [
    "Communication",
    "Written Communication",
    "Verbal Communication",
    "Presentation Skills",
    "Public Speaking",
    "Leadership",
    "Team Leadership",
    "People Management",
    "Mentoring",
    "Coaching",
    "Conflict Resolution",
    "Negotiation",
    "Problem Solving",
    "Critical Thinking",
    "Analytical Thinking",
    "Strategic Thinking",
    "Decision Making",
    "Time Management",
    "Prioritization",
    "Organization",
    "Adaptability",
    "Resilience",
    "Emotional Intelligence",
    "Collaboration",
    "Cross-functional Collaboration",
    "Stakeholder Management",
    "Influence Without Authority",
    "Change Management",
    "Creativity",
    "Innovation",
    "Continuous Learning",
    "Growth Mindset",
]

LANGUAGES = [
    "English",
    "Spanish",
    "Mandarin",
    "French",
    "German",
    "Japanese",
    "Korean",
    "Portuguese",
    "Italian",
    "Russian",
    "Arabic",
    "Hindi",
    "Dutch",
    "Swedish",
    "Polish",
    "Turkish",
]

CERTIFICATIONS = [
    "PMP",
    "CSM",
    "PSM",
    "SAFe",
    "PRINCE2",
    "ITIL",
    "CISSP",
    "CISM",
    "CISA",
    "CompTIA Security+",
    "AWS Certified",
    "Azure Certified",
    "GCP Certified",
    "CPA",
    "CFA",
    "FRM",
    "CAIA",
    "SHRM-CP",
    "SHRM-SCP",
    "PHR",
    "SPHR",
    "Six Sigma Green Belt",
    "Six Sigma Black Belt",
    "Lean Six Sigma",
    "Google Analytics",
    "HubSpot Certified",
    "Salesforce Certified",
    "Tableau Certified",
    "Power BI Certified",
]

# -----------------------------------------------------------------------------
# Combined Canonical Skills List
# -----------------------------------------------------------------------------
# This is the master list used by skill_extractor.py

CANONICAL_SKILLS: List[str] = (
    # Technical
    PROGRAMMING_LANGUAGES
    + ML_AI_FRAMEWORKS
    + DATA_SCIENCE_TOOLS
    + DATABASES
    + CLOUD_PLATFORMS
    + DEVOPS_TOOLS
    + WEB_FRAMEWORKS
    + MOBILE_DEVELOPMENT
    + EMBEDDED_SYSTEMS
    + SECURITY_SKILLS
    # Business
    + PROJECT_MANAGEMENT
    + PRODUCT_MANAGEMENT
    + BUSINESS_ANALYSIS
    + STRATEGY_OPERATIONS
    # Marketing/Sales
    + DIGITAL_MARKETING
    + MARKETING_ANALYTICS
    + BRAND_COMMUNICATIONS
    + SALES_SKILLS
    # Finance
    + FINANCE_ACCOUNTING
    + ACCOUNTING
    + INVESTMENT_BANKING
    + FINANCIAL_SERVICES
    # HR
    + HR_RECRUITING
    + HR_OPERATIONS
    + LEARNING_DEVELOPMENT
    # Design
    + UI_UX_DESIGN
    + GRAPHIC_DESIGN
    # Operations
    + SUPPLY_CHAIN
    + MANUFACTURING_OPERATIONS
    # Customer-facing
    + CUSTOMER_SERVICE
    + CUSTOMER_SUCCESS
    # Legal
    + LEGAL_COMPLIANCE
    # Healthcare
    + HEALTHCARE
    # Education
    + EDUCATION
    # General
    + SOFT_SKILLS
    + LANGUAGES
    + CERTIFICATIONS
)

# Remove duplicates while preserving order
_CANONICAL_SKILLS_SET: Set[str] = set()
CANONICAL_SKILLS_DEDUP: List[str] = []
for skill in CANONICAL_SKILLS:
    if skill not in _CANONICAL_SKILLS_SET:
        CANONICAL_SKILLS_DEDUP.append(skill)
        _CANONICAL_SKILLS_SET.add(skill)

# Export the deduplicated list
CANONICAL_SKILLS = CANONICAL_SKILLS_DEDUP


# -----------------------------------------------------------------------------
# Skill Categories (for future use - filtering, weighting, etc.)
# -----------------------------------------------------------------------------
SKILL_CATEGORIES: Dict[str, List[str]] = {
    # Technical
    "programming_languages": PROGRAMMING_LANGUAGES,
    "ml_ai_frameworks": ML_AI_FRAMEWORKS,
    "data_science_tools": DATA_SCIENCE_TOOLS,
    "databases": DATABASES,
    "cloud_platforms": CLOUD_PLATFORMS,
    "devops_tools": DEVOPS_TOOLS,
    "web_frameworks": WEB_FRAMEWORKS,
    "mobile_development": MOBILE_DEVELOPMENT,
    "embedded_systems": EMBEDDED_SYSTEMS,
    "security_skills": SECURITY_SKILLS,
    # Business
    "project_management": PROJECT_MANAGEMENT,
    "product_management": PRODUCT_MANAGEMENT,
    "business_analysis": BUSINESS_ANALYSIS,
    "strategy_operations": STRATEGY_OPERATIONS,
    # Marketing/Sales
    "digital_marketing": DIGITAL_MARKETING,
    "marketing_analytics": MARKETING_ANALYTICS,
    "brand_communications": BRAND_COMMUNICATIONS,
    "sales_skills": SALES_SKILLS,
    # Finance
    "finance_accounting": FINANCE_ACCOUNTING,
    "accounting": ACCOUNTING,
    "investment_banking": INVESTMENT_BANKING,
    "financial_services": FINANCIAL_SERVICES,
    # HR
    "hr_recruiting": HR_RECRUITING,
    "hr_operations": HR_OPERATIONS,
    "learning_development": LEARNING_DEVELOPMENT,
    # Design
    "ui_ux_design": UI_UX_DESIGN,
    "graphic_design": GRAPHIC_DESIGN,
    # Operations
    "supply_chain": SUPPLY_CHAIN,
    "manufacturing_operations": MANUFACTURING_OPERATIONS,
    # Customer-facing
    "customer_service": CUSTOMER_SERVICE,
    "customer_success": CUSTOMER_SUCCESS,
    # Legal
    "legal_compliance": LEGAL_COMPLIANCE,
    # Healthcare
    "healthcare": HEALTHCARE,
    # Education
    "education": EDUCATION,
    # General
    "soft_skills": SOFT_SKILLS,
    "languages": LANGUAGES,
    "certifications": CERTIFICATIONS,
}


# -----------------------------------------------------------------------------
# Utility Functions
# -----------------------------------------------------------------------------
def get_all_skills() -> List[str]:
    """Return all canonical skills."""
    return CANONICAL_SKILLS.copy()


def get_skills_by_category(category: str) -> List[str]:
    """Return skills for a specific category."""
    return SKILL_CATEGORIES.get(category, []).copy()


def get_all_categories() -> List[str]:
    """Return all category names."""
    return list(SKILL_CATEGORIES.keys())


def is_known_skill(skill: str) -> bool:
    """Check if a skill is in the canonical vocabulary."""
    return skill in _CANONICAL_SKILLS_SET


# -----------------------------------------------------------------------------
# For backward compatibility with job_parser.py
# The UNSTRUCTURED_SKILL_VOCABULARY was a subset used for unstructured text parsing
# We now use the full canonical list
# -----------------------------------------------------------------------------
UNSTRUCTURED_SKILL_VOCABULARY = CANONICAL_SKILLS