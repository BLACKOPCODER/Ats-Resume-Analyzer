# tests/test_parser.py

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.resume_parser import ResumeParser
from src.ats_scorer import ATSScorer
from src.job_matcher import JobMatcher
from src.error_detector import ErrorDetector

def test_resume_parser():
    """Test resume parser functionality."""
    print("Testing Resume Parser...")
    
    # Sample resume text
    sample_text = """
    John Doe
    Email: john.doe@example.com
    Phone: (123) 456-7890
    
    SUMMARY
    Experienced Software Engineer with 5 years of experience in Python and web development.
    
    EXPERIENCE
    Software Engineer at ABC Company
    - Developed web applications using Python and Django
    - Implemented RESTful APIs
    - Led a team of 3 developers
    
    EDUCATION
    Bachelor of Science in Computer Science
    XYZ University
    
    SKILLS
    Python, JavaScript, Django, React, SQL, Git
    """
    
    parser = ResumeParser()
    parsed_data = parser.parse(sample_text)
    
    assert parsed_data['contact_info']['email'] == 'john.doe@example.com'
    assert parsed_data['word_count'] > 0
    assert len(parsed_data['skills']['all']) > 0
    
    print("✅ Resume Parser tests passed!")

def test_ats_scorer():
    """Test ATS scorer functionality."""
    print("Testing ATS Scorer...")
    
    parser = ResumeParser()
    sample_text = """
    John Doe
    john.doe@example.com
    (123) 456-7890
    
    EXPERIENCE
    Software Engineer
    
    EDUCATION
    Bachelor's Degree
    
    SKILLS
    Python, JavaScript, Django
    """
    
    parsed_data = parser.parse(sample_text)
    scorer = ATSScorer()
    score_data = scorer.calculate_score(parsed_data)
    
    assert 'total_score' in score_data
    assert 0 <= score_data['total_score'] <= 100
    assert 'rating' in score_data
    
    print("✅ ATS Scorer tests passed!")

def test_job_matcher():
    """Test job matcher functionality."""
    print("Testing Job Matcher...")
    
    parser = ResumeParser()
    sample_text = """
    SKILLS
    Python, Machine Learning, TensorFlow, Data Analysis
    """
    
    parsed_data = parser.parse(sample_text)
    job_matcher = JobMatcher()
    matches = job_matcher.find_matching_roles(parsed_data, top_n=3)
    
    assert len(matches) > 0
    assert 'title' in matches[0]
    assert 'match_score' in matches[0]
    
    print("✅ Job Matcher tests passed!")

def test_error_detector():
    """Test error detector functionality."""
    print("Testing Error Detector...")
    
    parser = ResumeParser()
    sample_text = """
    John Doe
    
    Some text without proper sections.
    """
    
    parsed_data = parser.parse(sample_text)
    error_detector = ErrorDetector()
    analysis = error_detector.analyze_resume(parsed_data)
    
    assert 'issues' in analysis
    assert 'suggestions' in analysis
    assert 'warnings' in analysis
    
    print("✅ Error Detector tests passed!")

def run_all_tests():
    """Run all tests."""
    print("=" * 50)
    print("Running ATS Resume Analyzer Tests")
    print("=" * 50)
    print()
    
    try:
        test_resume_parser()
        test_ats_scorer()
        test_job_matcher()
        test_error_detector()
        
        print()
        print("=" * 50)
        print("✅ All tests passed successfully!")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"❌ Test failed: {str(e)}")
    except Exception as e:
        print(f"❌ Error running tests: {str(e)}")

if __name__ == "__main__":
    run_all_tests()