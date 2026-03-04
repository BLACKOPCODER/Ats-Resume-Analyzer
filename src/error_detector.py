# src/error_detector.py

import re
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import (
    REQUIRED_SECTIONS, MIN_WORD_COUNT, MAX_WORD_COUNT,
    ACTION_VERBS, COMMON_ISSUES
)

class ErrorDetector:
    """Detect errors, issues, and provide suggestions for resume improvement."""
    
    def __init__(self):
        """Initialize the error detector."""
        self.required_sections = REQUIRED_SECTIONS
        self.common_issues = COMMON_ISSUES
    
    def analyze_resume(self, parsed_data):
        """
        Perform comprehensive analysis of resume issues.
        
        Args:
            parsed_data: Parsed resume data
            
        Returns:
            dict: Issues and suggestions
        """
        issues = []
        suggestions = []
        warnings = []
        
        # Check for missing sections
        section_issues = self._check_sections(parsed_data)
        issues.extend(section_issues)
        
        # Check word count
        word_count_issues = self._check_word_count(parsed_data)
        issues.extend(word_count_issues)
        
        # Check contact information
        contact_issues = self._check_contact_info(parsed_data)
        issues.extend(contact_issues)
        
        # Check for action verbs
        action_verb_suggestions = self._check_action_verbs(parsed_data)
        suggestions.extend(action_verb_suggestions)
        
        # Check for quantifiable achievements
        achievement_suggestions = self._check_achievements(parsed_data)
        suggestions.extend(achievement_suggestions)
        
        # Check formatting
        formatting_warnings = self._check_formatting(parsed_data)
        warnings.extend(formatting_warnings)
        
        # Check for common mistakes
        common_mistakes = self._check_common_mistakes(parsed_data)
        issues.extend(common_mistakes)
        
        return {
            'issues': issues,
            'suggestions': suggestions,
            'warnings': warnings,
            'total_issues': len(issues),
            'total_suggestions': len(suggestions),
            'total_warnings': len(warnings)
        }
    
    def _check_sections(self, parsed_data):
        """Check for missing required sections."""
        issues = []
        sections = parsed_data['sections']
        
        for section in self.required_sections:
            if not sections.get(section, False):
                issues.append({
                    'type': 'missing_section',
                    'severity': 'high',
                    'message': f'Missing {section.title()} section',
                    'suggestion': f'Add a {section.title()} section to your resume'
                })
        
        return issues
    
    def _check_word_count(self, parsed_data):
        """Check if word count is appropriate."""
        issues = []
        word_count = parsed_data['word_count']
        
        if word_count < MIN_WORD_COUNT:
            issues.append({
                'type': 'word_count',
                'severity': 'medium',
                'message': f'Resume is too short ({word_count} words)',
                'suggestion': f'Add more details. Aim for at least {MIN_WORD_COUNT} words'
            })
        elif word_count > MAX_WORD_COUNT:
            issues.append({
                'type': 'word_count',
                'severity': 'medium',
                'message': f'Resume is too long ({word_count} words)',
                'suggestion': f'Reduce to {MAX_WORD_COUNT} words or less for better readability'
            })
        
        return issues
    
    def _check_contact_info(self, parsed_data):
        """Check completeness of contact information."""
        issues = []
        contact = parsed_data['contact_info']
        
        if not contact['email']:
            issues.append({
                'type': 'missing_contact',
                'severity': 'high',
                'message': 'Email address not found',
                'suggestion': 'Add a professional email address at the top of your resume'
            })
        
        if not contact['phone']:
            issues.append({
                'type': 'missing_contact',
                'severity': 'medium',
                'message': 'Phone number not found',
                'suggestion': 'Consider adding a phone number for better reachability'
            })
        
        return issues
    
    def _check_action_verbs(self, parsed_data):
        """Check for use of strong action verbs."""
        suggestions = []
        action_verbs_count = parsed_data['action_verbs_count']
        
        if action_verbs_count < 5:
            suggestions.append({
                'type': 'action_verbs',
                'priority': 'high',
                'message': f'Only {action_verbs_count} action verbs found',
                'suggestion': 'Use more strong action verbs like: Led, Developed, Implemented, Achieved, Optimized'
            })
        
        return suggestions
    
    def _check_achievements(self, parsed_data):
        """Check for quantifiable achievements."""
        suggestions = []
        text = parsed_data['cleaned_text']
        
        # Look for numbers and percentages
        numbers = re.findall(r'\d+%|\d+\+|\d+x|\$\d+', text)
        
        if len(numbers) < 3:
            suggestions.append({
                'type': 'achievements',
                'priority': 'high',
                'message': 'Few quantifiable achievements found',
                'suggestion': 'Add measurable achievements (e.g., "Increased sales by 30%", "Led team of 5", "Reduced costs by $10K")'
            })
        
        return suggestions
    
    def _check_formatting(self, parsed_data):
        """Check for formatting issues."""
        warnings = []
        text = parsed_data['original_text']
        
        # Check for excessive special characters
        special_chars = re.findall(r'[•◦▪▫●○■□]', text)
        if len(special_chars) > 50:
            warnings.append({
                'type': 'formatting',
                'message': 'Excessive use of bullet points or special characters',
                'suggestion': 'Some ATS systems may not parse special characters correctly'
            })
        
        # Check for multiple spaces
        multiple_spaces = re.findall(r'\s{3,}', text)
        if multiple_spaces:
            warnings.append({
                'type': 'formatting',
                'message': 'Inconsistent spacing detected',
                'suggestion': 'Use consistent spacing throughout the resume'
            })
        
        return warnings
    
    def _check_common_mistakes(self, parsed_data):
        """Check for common resume mistakes."""
        issues = []
        text = parsed_data['cleaned_text'].lower()
        
        # Check for personal pronouns (should be avoided)
        pronouns = ['i am', 'my ', 'me ', 'i have', 'i was']
        pronoun_count = sum(text.count(p) for p in pronouns)
        
        if pronoun_count > 3:
            issues.append({
                'type': 'writing_style',
                'severity': 'low',
                'message': 'Personal pronouns detected',
                'suggestion': 'Avoid using first-person pronouns (I, me, my). Use action verbs instead'
            })
        
        # Check for generic phrases
        generic_phrases = ['hard worker', 'team player', 'detail-oriented', 'go-getter']
        found_generic = [phrase for phrase in generic_phrases if phrase in text]
        
        if found_generic:
            issues.append({
                'type': 'content_quality',
                'severity': 'low',
                'message': 'Generic phrases found',
                'suggestion': f'Replace generic phrases like "{", ".join(found_generic[:2])}" with specific achievements'
            })
        
        return issues
    
    def get_priority_improvements(self, analysis_result):
        """
        Get prioritized list of improvements.
        
        Args:
            analysis_result: Result from analyze_resume
            
        Returns:
            list: Prioritized improvements
        """
        improvements = []
        
        # Add high severity issues first
        for issue in analysis_result['issues']:
            if issue['severity'] == 'high':
                improvements.append({
                    'priority': 1,
                    'category': 'Critical Issue',
                    'item': issue
                })
        
        # Add high priority suggestions
        for suggestion in analysis_result['suggestions']:
            if suggestion['priority'] == 'high':
                improvements.append({
                    'priority': 2,
                    'category': 'Important Suggestion',
                    'item': suggestion
                })
        
        # Add medium severity issues
        for issue in analysis_result['issues']:
            if issue['severity'] == 'medium':
                improvements.append({
                    'priority': 3,
                    'category': 'Issue',
                    'item': issue
                })
        
        # Add remaining items
        for issue in analysis_result['issues']:
            if issue['severity'] == 'low':
                improvements.append({
                    'priority': 4,
                    'category': 'Minor Issue',
                    'item': issue
                })
        
        return improvements