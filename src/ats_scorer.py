# src/ats_scorer.py

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import (
    SCORING_WEIGHTS, REQUIRED_SECTIONS, MIN_WORD_COUNT,
    MAX_WORD_COUNT, SCORE_THRESHOLDS
)

class ATSScorer:
    """Calculate ATS compatibility score for resumes."""
    
    def __init__(self):
        """Initialize the scorer with weights and thresholds."""
        self.weights = SCORING_WEIGHTS
        self.required_sections = REQUIRED_SECTIONS
    
    def calculate_score(self, parsed_data):
        """
        Calculate overall ATS score.
        
        Args:
            parsed_data: Parsed resume data
            
        Returns:
            dict: Score breakdown and total score
        """
        scores = {
            'keywords': self._score_keywords(parsed_data),
            'structure': self._score_structure(parsed_data),
            'sections': self._score_sections(parsed_data),
            'contact_info': self._score_contact_info(parsed_data),
            'experience': self._score_experience(parsed_data),
            'education': self._score_education(parsed_data)
        }
        
        # Calculate weighted total
        total_score = sum(scores[key] * self.weights[key] for key in scores)
        
        # Get rating
        rating = self._get_rating(total_score)
        
        return {
            'scores': scores,
            'total_score': round(total_score, 2),
            'rating': rating,
            'max_score': 100
        }
    
    def _score_keywords(self, parsed_data):
        """Score based on relevant keywords and skills."""
        total_skills = len(parsed_data['skills']['all'])
        action_verbs = parsed_data['action_verbs_count']
        
        # Calculate score based on skills and action verbs
        skill_score = min((total_skills / 15) * 70, 70)  # Max 70 points for skills
        verb_score = min((action_verbs / 10) * 30, 30)   # Max 30 points for action verbs
        
        return skill_score + verb_score
    
    def _score_structure(self, parsed_data):
        """Score based on resume structure and formatting."""
        word_count = parsed_data['word_count']
        
        # Check word count
        if MIN_WORD_COUNT <= word_count <= MAX_WORD_COUNT:
            word_score = 100
        elif word_count < MIN_WORD_COUNT:
            word_score = (word_count / MIN_WORD_COUNT) * 100
        else:
            # Penalize overly long resumes
            excess = word_count - MAX_WORD_COUNT
            word_score = max(100 - (excess / 100), 50)
        
        return word_score
    
    def _score_sections(self, parsed_data):
        """Score based on presence of important sections."""
        sections = parsed_data['sections']
        
        # Check required sections
        required_present = sum(sections.get(section, False) for section in self.required_sections)
        required_score = (required_present / len(self.required_sections)) * 100
        
        return required_score
    
    def _score_contact_info(self, parsed_data):
        """Score based on contact information completeness."""
        contact = parsed_data['contact_info']
        
        score = 0
        if contact['email']:
            score += 60
        if contact['phone']:
            score += 40
        
        return score
    
    def _score_experience(self, parsed_data):
        """Score based on experience section quality."""
        has_experience = parsed_data['sections'].get('experience', False)
        action_verbs = parsed_data['action_verbs_count']
        organizations = len(parsed_data['entities']['organizations'])
        
        score = 0
        
        if has_experience:
            score += 40
        
        # Bonus for action verbs (indicates good description)
        if action_verbs >= 5:
            score += 30
        elif action_verbs >= 3:
            score += 20
        elif action_verbs >= 1:
            score += 10
        
        # Bonus for company names
        if organizations >= 2:
            score += 30
        elif organizations >= 1:
            score += 20
        
        return min(score, 100)
    
    def _score_education(self, parsed_data):
        """Score based on education section."""
        has_education = parsed_data['sections'].get('education', False)
        
        return 100 if has_education else 0
    
    def _get_rating(self, score):
        """Get rating based on score."""
        if score >= SCORE_THRESHOLDS['excellent']:
            return 'Excellent'
        elif score >= SCORE_THRESHOLDS['good']:
            return 'Good'
        elif score >= SCORE_THRESHOLDS['average']:
            return 'Average'
        else:
            return 'Needs Improvement'
    
    def get_score_interpretation(self, score_data):
        """
        Provide interpretation of the ATS score.
        
        Args:
            score_data: Score breakdown data
            
        Returns:
            dict: Interpretation and recommendations
        """
        total_score = score_data['total_score']
        rating = score_data['rating']
        
        interpretations = {
            'Excellent': {
                'message': 'Your resume is highly ATS-compatible! It should pass most automated screening systems.',
                'color': 'success'
            },
            'Good': {
                'message': 'Your resume is well-optimized for ATS, but there\'s room for improvement.',
                'color': 'info'
            },
            'Average': {
                'message': 'Your resume needs optimization to improve ATS compatibility.',
                'color': 'warning'
            },
            'Needs Improvement': {
                'message': 'Your resume may struggle with ATS systems. Significant improvements needed.',
                'color': 'error'
            }
        }
        
        return interpretations.get(rating, interpretations['Average'])