#!/bin/bash

# setup.sh - Setup script for ATS Resume Analyzer

echo "🚀 Setting up ATS Resume Analyzer..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Download spaCy model
echo "📚 Downloading spaCy language model..."
python -m spacy download en_core_web_sm

echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run: streamlit run app.py"