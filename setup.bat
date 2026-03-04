@echo off
REM setup.bat - Setup script for ATS Resume Analyzer (Windows)

echo Setting up ATS Resume Analyzer...

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Download spaCy model
echo Downloading spaCy language model...
python -m spacy download en_core_web_sm

echo Setup complete!
echo.
echo To run the application:
echo 1. Activate virtual environment: venv\Scripts\activate.bat
echo 2. Run: streamlit run app.py

pause