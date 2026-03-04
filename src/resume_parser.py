# src/resume_parser.py

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.text_processor import TextProcessor
from config.settings import TECHNICAL_SKILLS, SOFT_SKILLS, ACTION_VERBS

class ResumeParser:
    """Parse and extract information from resumes."""
    
    def __init__(self):
        """Initialize the parser with text processor."""
        self.text_processor = TextProcessor()
    
    def parse(self, text):
        """
        Parse resume text and extract all relevant information.
        
        Args:
            text: Raw resume text
            
        Returns:
            dict: Parsed resume data
        """
        # Clean the text
        cleaned_text = self.text_processor.clean_text(text)
        
        # Extract contact information
        email = self.text_processor.extract_email(cleaned_text)
        phone = self.text_processor.extract_phone(cleaned_text)
        
        # Detect sections
        sections = self.text_processor.detect_sections(cleaned_text)
        
        # Extract skills
        technical_skills = self.text_processor.extract_skills(cleaned_text, TECHNICAL_SKILLS)
        soft_skills = self.text_processor.extract_skills(cleaned_text, SOFT_SKILLS)
        
        # Extract entities
        entities = self.text_processor.extract_entities(cleaned_text)
        
        # Count words
        word_count = self.text_processor.count_words(cleaned_text)
        
        # Check for action verbs
        action_verbs_found = self.text_processor.check_action_verbs(cleaned_text, ACTION_VERBS)
        
        # Compile parsed data
        parsed_data = {
            'original_text': text,
            'cleaned_text': cleaned_text,
            'contact_info': {
                'email': email,
                'phone': phone
            },
            'sections': sections,
            'skills': {
                'technical': technical_skills,
                'soft': soft_skills,
                'all': technical_skills + soft_skills
            },
            'entities': entities,
            'word_count': word_count,
            'action_verbs': action_verbs_found,
            'action_verbs_count': len(action_verbs_found)
        }
        
        return parsed_data
    
    def get_summary_stats(self, parsed_data):
        """
        Get summary statistics from parsed data.
        
        Args:
            parsed_data: Parsed resume dictionary
            
        Returns:
            dict: Summary statistics
        """
        stats = {
            'total_skills': len(parsed_data['skills']['all']),
            'technical_skills': len(parsed_data['skills']['technical']),
            'soft_skills': len(parsed_data['skills']['soft']),
            'word_count': parsed_data['word_count'],
            'sections_present': sum(parsed_data['sections'].values()),
            'total_sections': len(parsed_data['sections']),
            'has_email': parsed_data['contact_info']['email'] is not None,
            'has_phone': parsed_data['contact_info']['phone'] is not None,
            'action_verbs_count': parsed_data['action_verbs_count'],
            'organizations_found': len(parsed_data['entities']['organizations'])
        }
        
        return stats