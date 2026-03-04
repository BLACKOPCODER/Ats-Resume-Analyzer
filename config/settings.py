# config/settings.py

# ATS Scoring Weights
SCORING_WEIGHTS = {
    'keywords': 0.25,
    'structure': 0.20,
    'sections': 0.20,
    'contact_info': 0.15,
    'experience': 0.10,
    'education': 0.10
}

# Required Sections
REQUIRED_SECTIONS = [
    'experience',
    'education',
    'skills',
    'contact'
]

# Optional Sections
OPTIONAL_SECTIONS = [
    'summary',
    'projects',
    'certifications',
    'achievements',
    'languages'
]

# Common Keywords by Category
TECHNICAL_SKILLS = [
    'python', 'java', 'javascript', 'c++', 'sql', 'html', 'css',
    'react', 'angular', 'node.js', 'django', 'flask', 'spring',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'git',
    'machine learning', 'data science', 'artificial intelligence',
    'deep learning', 'tensorflow', 'pytorch', 'scikit-learn'
]

SOFT_SKILLS = [
    'leadership', 'communication', 'teamwork', 'problem solving',
    'critical thinking', 'time management', 'adaptability',
    'collaboration', 'creativity', 'analytical'
]

# Common Resume Issues
COMMON_ISSUES = {
    'no_quantifiable_achievements': 'Add quantifiable achievements (e.g., "Increased sales by 30%")',
    'missing_action_verbs': 'Use strong action verbs (e.g., Led, Developed, Implemented)',
    'too_long': 'Resume should ideally be 1-2 pages',
    'too_short': 'Resume seems incomplete, add more details',
    'generic_objective': 'Replace generic objective with a compelling summary',
    'missing_keywords': 'Add relevant industry keywords',
    'poor_formatting': 'Improve formatting for better ATS compatibility',
    'typos': 'Fix spelling and grammar errors'
}

# Action Verbs
ACTION_VERBS = [
    'achieved', 'administered', 'analyzed', 'built', 'collaborated',
    'created', 'designed', 'developed', 'established', 'executed',
    'generated', 'implemented', 'improved', 'increased', 'launched',
    'led', 'managed', 'optimized', 'orchestrated', 'organized',
    'planned', 'produced', 'reduced', 'resolved', 'streamlined'
]

# Email and Phone Regex Patterns
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_PATTERN = r'(\+\d{1,3}[-.\s]??)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'

# Minimum Word Count
MIN_WORD_COUNT = 200
MAX_WORD_COUNT = 1000

# Score Thresholds
SCORE_THRESHOLDS = {
    'excellent': 80,
    'good': 60,
    'average': 40,
    'poor': 0
}