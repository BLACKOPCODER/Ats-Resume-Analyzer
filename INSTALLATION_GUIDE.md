# ATS Resume Analyzer - Complete Installation & Usage Guide

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Project Structure](#project-structure)
6. [Customization](#customization)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

The **ATS Resume Analyzer** is a comprehensive Python-based tool built with Streamlit that helps job seekers optimize their resumes for Applicant Tracking Systems (ATS). It provides:

- **ATS Compatibility Scoring** (0-100)
- **Job Role Recommendations** based on skills
- **Detailed Resume Analysis**
- **Error Detection & Suggestions**
- **Interactive Visualizations**

---

## ✨ Features

### 1. ATS Score Calculation
- Analyzes resume against 6 key criteria
- Provides weighted scoring system
- Generates visual gauge chart
- Offers detailed breakdown by category

### 2. Job Role Matching
- Matches resume to 15+ job roles
- Uses TF-IDF and cosine similarity
- Calculates match percentage
- Suggests skills to add

### 3. Resume Parsing
- Extracts text from PDF and DOCX files
- Identifies contact information (email, phone)
- Detects resume sections
- Extracts technical and soft skills
- Uses NLP for entity recognition

### 4. Error Detection
- Identifies missing sections
- Checks word count
- Validates contact information
- Detects formatting issues
- Provides actionable suggestions

### 5. Visual Analytics
- Interactive charts and graphs
- Score breakdowns
- Skills distribution
- Section completeness

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 500MB free disk space

### Step-by-Step Installation

#### Option 1: Automatic Setup (Recommended)

**On Linux/Mac:**
```bash
# Navigate to project directory
cd ats-resume-analyzer

# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

**On Windows:**
```cmd
cd ats-resume-analyzer
setup.bat
```

#### Option 2: Manual Installation

**1. Create Virtual Environment**
```bash
python -m venv venv
```

**2. Activate Virtual Environment**

Linux/Mac:
```bash
source venv/bin/activate
```

Windows Command Prompt:
```cmd
venv\Scripts\activate.bat
```

Windows PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

**3. Upgrade pip**
```bash
python -m pip install --upgrade pip
```

**4. Install Dependencies**
```bash
pip install -r requirements.txt
```

**5. Download spaCy Language Model**
```bash
python -m spacy download en_core_web_sm
```

---

## 📖 Usage

### Starting the Application

1. **Activate virtual environment** (if not already active)
```bash
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

2. **Run the Streamlit app**
```bash
streamlit run app.py
```

3. **Access the application**
- Open browser at: `http://localhost:8501`
- Application will open automatically

### Using the Analyzer

1. **Upload Resume**
   - Click "Browse files" button
   - Select PDF or DOCX file
   - Wait for upload confirmation

2. **Analyze Resume**
   - Click "🔍 Analyze Resume" button
   - Wait for analysis to complete (~5-10 seconds)

3. **Review Results**
   - Navigate through 5 tabs:
     - **ATS Score**: Overall compatibility score
     - **Job Matches**: Recommended job roles
     - **Detailed Analysis**: Skills, sections, entities
     - **Issues & Suggestions**: Improvement areas
     - **Statistics**: Visual analytics

### Understanding Your Score

| Score Range | Rating | Meaning |
|-------------|--------|---------|
| 80-100 | Excellent | Highly ATS-compatible |
| 60-79 | Good | Well-optimized |
| 40-59 | Average | Needs optimization |
| 0-39 | Needs Improvement | Significant changes needed |

---

## 📁 Project Structure

```
ats-resume-analyzer/
│
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── QUICKSTART.md              # Quick start guide
├── INSTALLATION_GUIDE.md      # This file
├── setup.sh                   # Linux/Mac setup script
├── setup.bat                  # Windows setup script
├── .gitignore                 # Git ignore rules
│
├── config/
│   ├── __init__.py
│   └── settings.py            # Configuration settings
│       ├── Scoring weights
│       ├── Required sections
│       ├── Skill lists
│       ├── Common issues
│       └── Regex patterns
│
├── src/
│   ├── __init__.py
│   ├── resume_parser.py       # Parse and extract resume data
│   ├── ats_scorer.py          # Calculate ATS scores
│   ├── job_matcher.py         # Match to job roles
│   └── error_detector.py      # Detect issues and errors
│
├── utils/
│   ├── __init__.py
│   ├── file_handler.py        # Handle PDF/DOCX uploads
│   └── text_processor.py      # Text processing utilities
│
├── data/
│   └── job_roles.json         # Job roles database
│       └── 15 predefined roles with keywords
│
└── tests/
    ├── __init__.py
    └── test_parser.py         # Unit tests
```

---

## 🎨 Customization

### Adding New Job Roles

Edit `data/job_roles.json`:

```json
{
  "title": "Your Job Title",
  "keywords": ["keyword1", "keyword2", "keyword3"],
  "skills": ["skill1", "skill2", "skill3"]
}
```

### Adjusting Scoring Weights

Edit `config/settings.py`:

```python
SCORING_WEIGHTS = {
    'keywords': 0.25,      # 25%
    'structure': 0.20,     # 20%
    'sections': 0.20,      # 20%
    'contact_info': 0.15,  # 15%
    'experience': 0.10,    # 10%
    'education': 0.10      # 10%
}
```

### Adding Technical Skills

Edit `config/settings.py`:

```python
TECHNICAL_SKILLS = [
    'python', 'java', 'javascript',
    # Add your skills here
    'your_skill',
]
```

### Changing Score Thresholds

Edit `config/settings.py`:

```python
SCORE_THRESHOLDS = {
    'excellent': 80,   # 80-100
    'good': 60,        # 60-79
    'average': 40,     # 40-59
    'poor': 0          # 0-39
}
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. **Module Not Found Error**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
pip install -r requirements.txt
```

#### 2. **spaCy Model Error**
```
OSError: [E050] Can't find model 'en_core_web_sm'
```

**Solution:**
```bash
python -m spacy download en_core_web_sm
```

#### 3. **PDF Extraction Issues**
```
Error reading PDF: [error message]
```

**Solutions:**
- Ensure PDF is not encrypted
- Try converting PDF to DOCX
- Use Adobe PDF format if possible
- Check file is not corrupted

#### 4. **Port Already in Use**
```
OSError: [Errno 98] Address already in use
```

**Solution:**
```bash
streamlit run app.py --server.port 8502
```

#### 5. **Virtual Environment Not Activating**

**Windows:**
- Run PowerShell as Administrator
- Execute: `Set-ExecutionPolicy RemoteSigned`
- Try activation again

**Linux/Mac:**
- Ensure you're in project directory
- Check: `which python` points to venv

#### 6. **File Upload Not Working**

**Solutions:**
- Check file size (< 200MB)
- Ensure format is PDF or DOCX
- Clear browser cache
- Try different browser

---

## 🧪 Running Tests

```bash
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run tests
python tests/test_parser.py
```

Expected output:
```
==================================================
Running ATS Resume Analyzer Tests
==================================================

Testing Resume Parser...
✅ Resume Parser tests passed!
Testing ATS Scorer...
✅ ATS Scorer tests passed!
Testing Job Matcher...
✅ Job Matcher tests passed!
Testing Error Detector...
✅ Error Detector tests passed!

==================================================
✅ All tests passed successfully!
==================================================
```

---

## 📊 Performance Tips

1. **Resume Size**: Keep resumes under 2 pages (500-1000 words)
2. **File Format**: DOCX typically parses better than PDF
3. **Clear Sections**: Use standard section headers
4. **Simple Formatting**: Avoid complex tables and graphics

---

## 🔒 Privacy & Security

- All processing is done locally
- No data is sent to external servers
- Uploaded files are processed in memory
- No data is stored permanently

---

## 🤝 Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

## 📝 License

MIT License - feel free to use and modify

---

## 💡 Tips for Best Results

### Resume Writing Best Practices

1. **Use Keywords**
   - Include industry-specific terms
   - Match job description keywords
   - Use both acronyms and full terms (e.g., "AI" and "Artificial Intelligence")

2. **Action Verbs**
   - Start bullet points with strong verbs
   - Use: Achieved, Developed, Led, Implemented, Optimized
   - Avoid: Responsible for, Worked on, Helped with

3. **Quantify Achievements**
   - Include numbers: "Increased sales by 30%"
   - Show impact: "Managed budget of $500K"
   - Demonstrate scale: "Led team of 10 engineers"

4. **Clear Structure**
   - Use standard section headers
   - Maintain consistent formatting
   - Keep it simple and clean

5. **Complete Sections**
   - Experience with dates and companies
   - Education with degrees and institutions
   - Skills with specific technologies
   - Contact information (email and phone)

---

## 🆘 Getting Help

If you encounter issues:

1. Check this guide first
2. Review error messages carefully
3. Ensure all dependencies are installed
4. Try with a different resume file
5. Check Python version compatibility

---

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [spaCy Documentation](https://spacy.io/usage)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [ATS Resume Writing Guide](https://www.indeed.com/career-advice/resumes-cover-letters/ats-resume)

---

## 📅 Version History

- **v1.0.0** - Initial release
  - Basic ATS scoring
  - Job role matching
  - Error detection
  - PDF/DOCX support
  - Interactive dashboard

---

**Happy Job Hunting! 🚀**