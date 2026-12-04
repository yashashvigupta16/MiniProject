
import re


# Maps alternative skill names to one standard name.
SKILL_ALIASES = {
    # =============================================================================
    # TECHNICAL SKILLS
    # =============================================================================
    "py": "Python",
    "python": "Python",
    "python programming": "Python",
    "python language": "Python",

    "js": "JavaScript",
    "javascript programming": "JavaScript",

    "ml": "Machine Learning",
    "machine learning": "Machine Learning",

    "dl": "Deep Learning",
    "deep learning": "Deep Learning",

    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "scikit-learn": "Scikit-learn",

    "ms excel": "Microsoft Excel",
    "microsoft excel": "Microsoft Excel",
    "excel": "Microsoft Excel",

    "ms word": "Microsoft Word",
    "microsoft word": "Microsoft Word",

    "postgres": "PostgreSQL",
    "postgre sql": "PostgreSQL",

    "tf": "TensorFlow",
    "tensorflow": "TensorFlow",

    "pytorch": "PyTorch",
    "torch": "PyTorch",

    "html5": "HTML",
    "css3": "CSS",

    "node": "Node.js",
    "nodejs": "Node.js",

    "k8s": "Kubernetes",
    "kubernetes": "Kubernetes",
    "docker": "Docker",
    "aws": "AWS",
    "azure": "Azure",
    "gcp": "Google Cloud Platform",
    "google cloud": "Google Cloud Platform",

    # =============================================================================
    # PROJECT MANAGEMENT
    # =============================================================================
    "pm": "Project Management",
    "project mgmt": "Project Management",
    "agile methodology": "Agile",
    "scrum master": "Scrum",
    "scrum": "Scrum",
    "kanban board": "Kanban",
    "jira": "Jira",
    "confluence": "Confluence",
    "asana": "Asana",
    "trello": "Trello",
    "pmp": "PMP",
    "prince2": "PRINCE2",

    # =============================================================================
    # PRODUCT MANAGEMENT
    # =============================================================================
    "pm": "Product Management",
    "product manager": "Product Management",
    "product owner": "Product Management",
    "product strategy": "Product Strategy",
    "roadmap": "Product Roadmap",
    "mvp": "MVP Definition",
    "product analytics": "Product Analytics",
    "a/b testing": "A/B Testing",
    "ab testing": "A/B Testing",
    "okrs": "OKRs",
    "kpis": "KPIs",

    # =============================================================================
    # BUSINESS ANALYSIS
    # =============================================================================
    "ba": "Business Analysis",
    "business analyst": "Business Analysis",
    "requirements gathering": "Requirements Gathering",
    "process mapping": "Process Mapping",
    "gap analysis": "Gap Analysis",
    "use case": "Use Cases",
    "user story": "User Stories",
    "functional spec": "Functional Specifications",
    "non-functional requirements": "Non-Functional Requirements",
    "stakeholder analysis": "Stakeholder Analysis",
    "swot": "SWOT Analysis",
    "root cause analysis": "Root Cause Analysis",
    "bpmn": "BPMN",
    "uml": "UML",

    # =============================================================================
    # MARKETING
    # =============================================================================
    "seo": "SEO",
    "search engine optimization": "SEO",
    "sem": "SEM",
    "search engine marketing": "SEM",
    "google ads": "Google Ads",
    "adwords": "Google Ads",
    "facebook ads": "Facebook Ads",
    "linkedin ads": "LinkedIn Ads",
    "content marketing": "Content Marketing",
    "email marketing": "Email Marketing",
    "marketing automation": "Marketing Automation",
    "hubspot": "HubSpot",
    "marketo": "Marketo",
    "pardot": "Pardot",
    "mailchimp": "Mailchimp",
    "social media marketing": "Social Media Marketing",
    "cro": "Conversion Rate Optimization",
    "conversion rate optimization": "Conversion Rate Optimization",
    "landing page": "Landing Page Optimization",

    # =============================================================================
    # MARKETING ANALYTICS
    # =============================================================================
    "ga": "Google Analytics",
    "ga4": "GA4",
    "google analytics": "Google Analytics",
    "adobe analytics": "Adobe Analytics",
    "mixpanel": "Mixpanel",
    "amplitude": "Amplitude",
    "attribution": "Attribution Modeling",
    "customer segmentation": "Customer Segmentation",
    "cohort analysis": "Cohort Analysis",
    "funnel analysis": "Funnel Analysis",
    "roi": "ROI Analysis",
    "marketing mix modeling": "Marketing Mix Modeling",

    # =============================================================================
    # SALES
    # =============================================================================
    "b2b sales": "B2B Sales",
    "b2c sales": "B2C Sales",
    "enterprise sales": "Enterprise Sales",
    "saas sales": "SaaS Sales",
    "solution selling": "Solution Selling",
    "consultative selling": "Consultative Selling",
    "spin selling": "SPIN Selling",
    "challenger sale": "Challenger Sale",
    "salesforce": "Salesforce",
    "sfdc": "Salesforce",
    "hubspot crm": "HubSpot CRM",
    "pipedrive": "Pipedrive",
    "outreach": "Outreach",
    "salesloft": "Salesloft",
    "lead gen": "Lead Generation",
    "lead generation": "Lead Generation",
    "prospecting": "Prospecting",
    "cold calling": "Cold Calling",
    "pipeline": "Pipeline Management",
    "forecasting": "Forecasting",
    "negotiation": "Negotiation",
    "account management": "Account Management",
    "customer success": "Customer Success",
    "upselling": "Upselling",
    "cross selling": "Cross-selling",
    "churn": "Churn Reduction",

    # =============================================================================
    # FINANCE & ACCOUNTING
    # =============================================================================
    "fp&a": "FP&A",
    "financial planning": "FP&A",
    "dcfs": "DCF Modeling",
    "dcf": "DCF Modeling",
    "comps": "Comparable Company Analysis",
    "comparable companies": "Comparable Company Analysis",
    "precedents": "Precedent Transactions",
    "lbo": "LBO Modeling",
    "merger model": "Merger Modeling",
    "variance analysis": "Variance Analysis",
    "month end close": "Month-End Close",
    "year end close": "Year-End Close",
    "rev rec": "Revenue Recognition",
    "revenue recognition": "Revenue Recognition",
    "ap": "Accounts Payable",
    "ar": "Accounts Receivable",
    "gl": "General Ledger",
    "bank rec": "Bank Reconciliation",
    "fixed assets": "Fixed Assets",
    "depr": "Depreciation",
    "tax": "Tax Accounting",
    "sox": "SOX Compliance",
    "erp": "ERP Systems",
    "netsuite": "NetSuite",
    "quickbooks": "QuickBooks",
    "xero": "Xero",

    # =============================================================================
    # INVESTMENT BANKING
    # =============================================================================
    "ib": "Investment Banking",
    "m&a": "M&A",
    "mergers and acquisitions": "M&A",
    "capital markets": "Capital Markets",
    "ecm": "Equity Capital Markets",
    "dcm": "Debt Capital Markets",
    "equity research": "Equity Research",
    "ipo": "IPO",
    "follow on": "Follow-on Offerings",
    "private placement": "Private Placement",
    "levfin": "Leveraged Finance",
    "restructuring": "Restructuring",
    "due diligence": "Due Diligence",
    "pitch book": "Pitch Books",
    "deal execution": "Deal Execution",

    # =============================================================================
    # HR & RECRUITING
    # =============================================================================
    "ta": "Talent Acquisition",
    "talent acquisition": "Talent Acquisition",
    "technical recruiting": "Technical Recruiting",
    "exec search": "Executive Search",
    "sourcing": "Sourcing",
    "boolean": "Boolean Search",
    "linkedin recruiter": "LinkedIn Recruiter",
    "ats": "ATS",
    "greenhouse": "Greenhouse",
    "lever": "Lever",
    "workday": "Workday",
    "bamboohr": "BambooHR",
    "interviewing": "Interviewing",
    "behavioral interview": "Behavioral Interviewing",
    "candidate experience": "Candidate Experience",
    "employer brand": "Employer Branding",
    "diversity recruiting": "Diversity Recruiting",
    "university recruiting": "University Recruiting",
    "offer management": "Offer Management",
    "onboarding": "Onboarding",

    # =============================================================================
    # HR OPERATIONS
    # =============================================================================
    "hris": "HRIS",
    "payroll": "Payroll",
    "benefits admin": "Benefits Administration",
    "comp planning": "Compensation Planning",
    "salary benchmarking": "Salary Benchmarking",
    "equity admin": "Equity Administration",
    "hr compliance": "HR Compliance",
    "employment law": "Employment Law",
    "fmla": "FMLA",
    "ada": "ADA",
    "eeoc": "EEOC",
    "i-9": "I-9 Compliance",
    "employee relations": "Employee Relations",
    "performance management": "Performance Management",
    "succession planning": "Succession Planning",
    "workforce planning": "Workforce Planning",
    "hr analytics": "HR Analytics",
    "people analytics": "People Analytics",

    # =============================================================================
    # DESIGN
    # =============================================================================
    "ui design": "UI Design",
    "ux design": "UX Design",
    "product design": "Product Design",
    "interaction design": "Interaction Design",
    "user research": "User Research",
    "usability testing": "Usability Testing",
    "wireframing": "Wireframing",
    "prototyping": "Prototyping",
    "figma": "Figma",
    "sketch": "Sketch",
    "adobe xd": "Adobe XD",
    "invision": "InVision",
    "framer": "Framer",
    "design system": "Design Systems",
    "design tokens": "Design Tokens",
    "a11y": "Accessibility",
    "wcag": "WCAG",
    "information architecture": "Information Architecture",
    "user flows": "User Flows",
    "journey mapping": "Journey Mapping",

    # =============================================================================
    # SUPPLY CHAIN & OPERATIONS
    # =============================================================================
    "scm": "Supply Chain Management",
    "supply chain": "Supply Chain Management",
    "demand planning": "Demand Planning",
    "supply planning": "Supply Planning",
    "s&op": "S&OP",
    "inventory optimization": "Inventory Optimization",
    "wms": "WMS",
    "warehouse management": "Warehouse Management",
    "tms": "TMS",
    "transportation management": "Transportation Management",
    "freight forwarding": "Freight Forwarding",
    "customs brokerage": "Customs Brokerage",
    "supplier management": "Supplier Management",
    "strategic sourcing": "Strategic Sourcing",
    "category management": "Category Management",
    "e-procurement": "E-Procurement",
    "ariba": "Ariba",
    "coupa": "Coupa",

    # =============================================================================
    # MANUFACTURING
    # =============================================================================
    "lean manufacturing": "Lean Manufacturing",
    "six sigma": "Six Sigma",
    "kaizen": "Kaizen",
    "5s": "5S",
    "value stream mapping": "Value Stream Mapping",
    "spc": "Statistical Process Control",
    "quality management": "Quality Management",
    "iso 9001": "ISO 9001",
    "gmp": "GMP",
    "capa": "CAPA",
    "fmea": "FMEA",
    "ppap": "PPAP",
    "apqp": "APQP",
    "mrp": "MRP",
    "erp": "ERP",
    "sap": "SAP",
    "oracle erp": "Oracle",
    "dynamics": "Microsoft Dynamics",

    # =============================================================================
    # CUSTOMER SERVICE & SUCCESS
    # =============================================================================
    "customer support": "Customer Support",
    "tech support": "Technical Support",
    "help desk": "Help Desk",
    "servicenow": "ServiceNow",
    "zendesk": "Zendesk",
    "freshdesk": "Freshdesk",
    "intercom": "Intercom",
    "ticket management": "Ticket Management",
    "sla": "SLA Management",
    "escalation": "Escalation Management",
    "knowledge base": "Knowledge Base",
    "self service": "Self-Service",
    "csat": "CSAT",
    "nps": "NPS",
    "fcr": "First Contact Resolution",

    "cs": "Customer Success",
    "account management": "Account Management",
    "onboarding": "Onboarding",
    "adoption": "Adoption",
    "renewal": "Renewal Management",
    "expansion": "Expansion Revenue",
    "health score": "Health Scoring",
    "qbr": "QBR",
    "ebr": "Executive Business Reviews",
    "churn prevention": "Churn Prevention",
    "customer advocacy": "Customer Advocacy",
    "gainsight": "Gainsight",
    "totango": "Totango",
    "churnzero": "ChurnZero",

    # =============================================================================
    # LEGAL & COMPLIANCE
    # =============================================================================
    "contract law": "Contract Law",
    "corporate law": "Corporate Law",
    "employment law": "Employment Law",
    "ip": "Intellectual Property",
    "data privacy": "Data Privacy",
    "gdpr": "GDPR",
    "ccpa": "CCPA",
    "hipaa": "HIPAA",
    "regulatory compliance": "Regulatory Compliance",
    "risk assessment": "Risk Assessment",
    "policy development": "Policy Development",
    "legal research": "Legal Research",
    "litigation": "Litigation",
    "arbitration": "Arbitration",
    "mediation": "Mediation",
    "due diligence": "Due Diligence",
    "corporate governance": "Corporate Governance",
    "securities law": "Securities Law",

    # =============================================================================
    # HEALTHCARE & LIFE SCIENCES
    # =============================================================================
    "clinical research": "Clinical Research",
    "clinical trials": "Clinical Trials",
    "gcp": "GCP",
    "fda": "FDA Regulations",
    "medical writing": "Medical Writing",
    "regulatory affairs": "Regulatory Affairs",
    "pharmacovigilance": "Pharmacovigilance",
    "drug safety": "Drug Safety",
    "medical affairs": "Medical Affairs",
    "health economics": "Health Economics",
    "outcomes research": "Outcomes Research",
    "rwe": "Real World Evidence",
    "biostatistics": "Biostatistics",
    "cdisc": "CDISC",
    "sdtm": "SDTM",
    "adam": "ADaM",
    "edc": "Electronic Data Capture",
    "medidata": "Medidata",
    "veeva": "Veeva",

    # =============================================================================
    # EDUCATION
    # =============================================================================
    "teaching": "Teaching",
    "curriculum development": "Curriculum Development",
    "instructional design": "Instructional Design",
    "e-learning": "E-Learning Development",
    "lms": "LMS Administration",
    "canvas": "Canvas",
    "blackboard": "Blackboard",
    "moodle": "Moodle",
    "assessment design": "Assessment Design",
    "differentiated instruction": "Differentiated Instruction",
    "classroom management": "Classroom Management",
    "special education": "Special Education",
    "adult learning": "Adult Learning",
    "corporate training": "Corporate Training",
    "workshop facilitation": "Workshop Facilitation",
    "public speaking": "Public Speaking",
    "presentation skills": "Presentation Skills",

    # =============================================================================
    # SOFT SKILLS
    # =============================================================================
    "communication": "Communication",
    "written communication": "Written Communication",
    "verbal communication": "Verbal Communication",
    "presentation skills": "Presentation Skills",
    "public speaking": "Public Speaking",
    "leadership": "Leadership",
    "team leadership": "Team Leadership",
    "people management": "People Management",
    "mentoring": "Mentoring",
    "coaching": "Coaching",
    "conflict resolution": "Conflict Resolution",
    "negotiation": "Negotiation",
    "problem solving": "Problem Solving",
    "critical thinking": "Critical Thinking",
    "analytical thinking": "Analytical Thinking",
    "strategic thinking": "Strategic Thinking",
    "decision making": "Decision Making",
    "time management": "Time Management",
    "prioritization": "Prioritization",
    "organization": "Organization",
    "adaptability": "Adaptability",
    "resilience": "Resilience",
    "emotional intelligence": "Emotional Intelligence",
    "collaboration": "Collaboration",
    "cross-functional": "Cross-functional Collaboration",
    "stakeholder management": "Stakeholder Management",
    "influence": "Influence Without Authority",
    "change management": "Change Management",
    "creativity": "Creativity",
    "innovation": "Innovation",
    "continuous learning": "Continuous Learning",
    "growth mindset": "Growth Mindset",

    # =============================================================================
    # LANGUAGES
    # =============================================================================
    "english": "English",
    "spanish": "Spanish",
    "mandarin": "Mandarin",
    "french": "French",
    "german": "German",
    "japanese": "Japanese",
    "korean": "Korean",
    "portuguese": "Portuguese",
    "italian": "Italian",
    "russian": "Russian",
    "arabic": "Arabic",
    "hindi": "Hindi",

    # =============================================================================
    # CERTIFICATIONS
    # =============================================================================
    "pmp": "PMP",
    "csm": "CSM",
    "psm": "PSM",
    "safe": "SAFe",
    "prince2": "PRINCE2",
    "itil": "ITIL",
    "cissp": "CISSP",
    "cism": "CISM",
    "cisa": "CISA",
    "security+": "CompTIA Security+",
    "aws certified": "AWS Certified",
    "azure certified": "Azure Certified",
    "gcp certified": "GCP Certified",
    "cpa": "CPA",
    "cfa": "CFA",
    "frm": "FRM",
    "caia": "CAIA",
    "shrm-cp": "SHRM-CP",
    "shrm-scp": "SHRM-SCP",
    "phr": "PHR",
    "sphr": "SPHR",
    "six sigma green belt": "Six Sigma Green Belt",
    "six sigma black belt": "Six Sigma Black Belt",
    "lean six sigma": "Lean Six Sigma",
    "google analytics": "Google Analytics",
    "hubspot certified": "HubSpot Certified",
    "salesforce certified": "Salesforce Certified",
    "tableau certified": "Tableau Certified",
    "power bi certified": "Power BI Certified",
}


def normalize_skill(skill: str) -> str:

    if not isinstance(skill, str):
        raise TypeError("Skill must be a string.")

    skill = skill.strip()

    if not skill:
        return ""

    # Normalize whitespace and casing for lookup.
    lookup_key = re.sub(r"\s+", " ", skill).casefold()

    # Return standardized alias if available.
    if lookup_key in SKILL_ALIASES:
        return SKILL_ALIASES[lookup_key]

    # Preserve unknown skills while removing extra whitespace.
    return re.sub(r"\s+", " ", skill)


def normalize_skills(skills: list) -> list:

    if not isinstance(skills, list):
        raise TypeError("Skills must be provided as a list.")

    normalized = []
    seen = set()

    for skill in skills:

        standard_skill = normalize_skill(skill)

        if not standard_skill:
            continue

        lookup_key = standard_skill.casefold()

        if lookup_key not in seen:
            normalized.append(standard_skill)
            seen.add(lookup_key)

    return normalized
