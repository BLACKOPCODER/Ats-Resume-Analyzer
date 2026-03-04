# ATS Resume Analyzer 🎯

An intelligent Resume Analysis Tool that evaluates resumes against ATS (Applicant Tracking System) standards, provides scoring, suggests job roles, and identifies areas for improvement.

## Features

- **ATS Score Calculation**: Get a comprehensive score based on multiple factors
- **Job Role Recommendations**: AI-powered job role suggestions based on skills and experience
- **Resume Analysis**: Detailed breakdown of strengths and weaknesses
- **Error Detection**: Identifies spelling mistakes, formatting issues, and missing sections
- **Keyword Optimization**: Suggests relevant keywords to improve ATS compatibility
- **Visual Analytics**: Interactive charts and graphs for better insights

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ats-resume-analyzer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

## Project Structure

```
ats-resume-analyzer/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── config/
│   └── settings.py            # Configuration settings
├── src/
│   ├── resume_parser.py       # Resume parsing logic
│   ├── ats_scorer.py          # ATS scoring engine
│   ├── job_matcher.py         # Job role recommendation
│   └── error_detector.py      # Error and suggestion detector
├── utils/
│   ├── file_handler.py        # File upload and processing
│   └── text_processor.py      # Text processing utilities
├── data/
│   └── job_roles.json         # Job roles database
└── tests/
    └── test_parser.py         # Unit tests
```

## How It Works

1. **Upload Resume**: Support for PDF and DOCX formats
2. **Parse Content**: Extracts text and analyzes structure
3. **Calculate ATS Score**: Evaluates based on:
   - Keywords and skills match
   - Resume structure and formatting
   - Section completeness
   - Contact information presence
   - Experience and education details
4. **Generate Recommendations**: Provides actionable insights
5. **Suggest Job Roles**: Matches skills to relevant positions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License