# utils/text_processor.py

import re
import spacy
from collections import Counter

class TextProcessor:
    """Process and analyze text from resumes."""
    
    def __init__(self):
        """Initialize spaCy model."""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading spaCy model...")
            import os
            os.system("python -m spacy download en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")
    
    def clean_text(self, text):
        """
        Clean and normalize text.
        
        Args:
            text: Raw text string
            
        Returns:
            str: Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,;:()\-@+]', '', text)
        return text.strip()
    
    def extract_email(self, text):
        """Extract email addresses from text."""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None
    
    def extract_phone(self, text):
        """Extract phone numbers from text."""
        phone_pattern = r'(\+\d{1,3}[-.\s]??)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phones = re.findall(phone_pattern, text)
        return phones[0] if phones else None
    
    def extract_skills(self, text, skill_list):
        """
        Extract skills from text based on a predefined skill list.
        
        Args:
            text: Resume text
            skill_list: List of skills to search for
            
        Returns:
            list: Found skills
        """
        text_lower = text.lower()
        found_skills = []
        
        for skill in skill_list:
            # Use word boundary regex to avoid partial matches
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.append(skill)
        
        return found_skills
    
    def detect_sections(self, text):
        """
        Detect common resume sections.
        
        Args:
            text: Resume text
            
        Returns:
            dict: Detected sections
        """
        sections = {
            'experience': False,
            'education': False,
            'skills': False,
            'summary': False,
            'projects': False,
            'certifications': False,
            'contact': False
        }
        
        text_lower = text.lower()
        
        # Check for experience section
        if re.search(r'\b(experience|work history|employment)\b', text_lower):
            sections['experience'] = True
        
        # Check for education section
        if re.search(r'\b(education|academic|degree|university|college)\b', text_lower):
            sections['education'] = True
        
        # Check for skills section
        if re.search(r'\b(skills|technical skills|competencies)\b', text_lower):
            sections['skills'] = True
        
        # Check for summary/objective
        if re.search(r'\b(summary|objective|profile|about)\b', text_lower):
            sections['summary'] = True
        
        # Check for projects
        if re.search(r'\b(projects|portfolio)\b', text_lower):
            sections['projects'] = True
        
        # Check for certifications
        if re.search(r'\b(certifications|certificates|licenses)\b', text_lower):
            sections['certifications'] = True
        
        # Check for contact info
        if self.extract_email(text) or self.extract_phone(text):
            sections['contact'] = True
        
        return sections
    
    def count_words(self, text):
        """Count words in text."""
        words = text.split()
        return len(words)
    
    def extract_entities(self, text):
        """
        Extract named entities using spaCy.
        
        Args:
            text: Resume text
            
        Returns:
            dict: Extracted entities
        """
        doc = self.nlp(text[:100000])  # Limit to 100k chars for performance
        
        entities = {
            'organizations': [],
            'locations': [],
            'dates': [],
            'persons': []
        }
        
        for ent in doc.ents:
            if ent.label_ == 'ORG':
                entities['organizations'].append(ent.text)
            elif ent.label_ == 'GPE':
                entities['locations'].append(ent.text)
            elif ent.label_ == 'DATE':
                entities['dates'].append(ent.text)
            elif ent.label_ == 'PERSON':
                entities['persons'].append(ent.text)
        
        return entities
    
    def check_action_verbs(self, text, action_verbs):
        """
        Check for action verbs in the resume.
        
        Args:
            text: Resume text
            action_verbs: List of action verbs
            
        Returns:
            list: Found action verbs
        """
        text_lower = text.lower()
        found_verbs = []
        
        for verb in action_verbs:
            if verb.lower() in text_lower:
                found_verbs.append(verb)
        
        return found_verbs