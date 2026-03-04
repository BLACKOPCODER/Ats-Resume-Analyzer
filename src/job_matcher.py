# src/job_matcher.py

import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class JobMatcher:
    """Match resume to suitable job roles based on skills and keywords."""
    
    def __init__(self, job_roles_path=None):
        """
        Initialize job matcher with job roles database.
        
        Args:
            job_roles_path: Path to job roles JSON file
        """
        if job_roles_path is None:
            # Default path
            current_dir = os.path.dirname(os.path.abspath(__file__))
            job_roles_path = os.path.join(os.path.dirname(current_dir), 'data', 'job_roles.json')
        
        with open(job_roles_path, 'r') as f:
            data = json.load(f)
            self.job_roles = data['job_roles']
    
    def find_matching_roles(self, parsed_data, top_n=5):
        """
        Find matching job roles based on resume content.
        
        Args:
            parsed_data: Parsed resume data
            top_n: Number of top matches to return
            
        Returns:
            list: Top matching job roles with scores
        """
        # Extract skills from resume
        resume_skills = parsed_data['skills']['all']
        resume_text = ' '.join(resume_skills).lower()
        
        # Calculate match scores for each job role
        matches = []
        
        for job in self.job_roles:
            job_text = ' '.join(job['keywords'] + job['skills']).lower()
            
            # Calculate similarity
            similarity_score = self._calculate_similarity(resume_text, job_text)
            
            # Calculate keyword match percentage
            keyword_matches = self._count_keyword_matches(resume_skills, job['keywords'])
            skill_matches = self._count_keyword_matches(resume_skills, job['skills'])
            
            total_keywords = len(job['keywords']) + len(job['skills'])
            match_percentage = ((keyword_matches + skill_matches) / total_keywords) * 100 if total_keywords > 0 else 0
            
            # Combined score
            final_score = (similarity_score * 0.6 + match_percentage * 0.4)
            
            matches.append({
                'title': job['title'],
                'match_score': round(final_score, 2),
                'matched_keywords': keyword_matches,
                'total_keywords': len(job['keywords']),
                'matched_skills': skill_matches,
                'total_skills': len(job['skills']),
                'job_keywords': job['keywords'][:5],  # Show top 5 keywords
                'job_skills': job['skills'][:5]  # Show top 5 skills
            })
        
        # Sort by match score
        matches.sort(key=lambda x: x['match_score'], reverse=True)
        
        return matches[:top_n]
    
    def _calculate_similarity(self, text1, text2):
        """Calculate cosine similarity between two text strings."""
        if not text1 or not text2:
            return 0.0
        
        try:
            vectorizer = TfidfVectorizer()
            vectors = vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
            return similarity * 100  # Convert to percentage
        except:
            return 0.0
    
    def _count_keyword_matches(self, resume_skills, job_keywords):
        """Count how many job keywords are present in resume skills."""
        resume_skills_lower = [skill.lower() for skill in resume_skills]
        matches = 0
        
        for keyword in job_keywords:
            if any(keyword.lower() in skill for skill in resume_skills_lower):
                matches += 1
        
        return matches
    
    def get_skill_gaps(self, parsed_data, job_title):
        """
        Identify skill gaps for a specific job role.
        
        Args:
            parsed_data: Parsed resume data
            job_title: Target job title
            
        Returns:
            dict: Missing skills and recommendations
        """
        # Find the job role
        target_job = None
        for job in self.job_roles:
            if job['title'].lower() == job_title.lower():
                target_job = job
                break
        
        if not target_job:
            return None
        
        # Get resume skills
        resume_skills_lower = [skill.lower() for skill in parsed_data['skills']['all']]
        
        # Find missing keywords
        missing_keywords = []
        for keyword in target_job['keywords']:
            if not any(keyword.lower() in skill for skill in resume_skills_lower):
                missing_keywords.append(keyword)
        
        # Find missing skills
        missing_skills = []
        for skill in target_job['skills']:
            if not any(skill.lower() in rs for rs in resume_skills_lower):
                missing_skills.append(skill)
        
        return {
            'job_title': job_title,
            'missing_keywords': missing_keywords[:10],  # Top 10
            'missing_skills': missing_skills[:10],  # Top 10
            'total_gaps': len(missing_keywords) + len(missing_skills)
        }
    
    def suggest_skills_to_add(self, parsed_data, top_n=3):
        """
        Suggest skills to add based on top matching job roles.
        
        Args:
            parsed_data: Parsed resume data
            top_n: Number of top job roles to consider
            
        Returns:
            list: Suggested skills to add
        """
        top_matches = self.find_matching_roles(parsed_data, top_n)
        
        suggestions = {}
        
        for match in top_matches:
            job_title = match['title']
            gap_analysis = self.get_skill_gaps(parsed_data, job_title)
            
            if gap_analysis:
                for keyword in gap_analysis['missing_keywords'][:5]:
                    if keyword not in suggestions:
                        suggestions[keyword] = []
                    suggestions[keyword].append(job_title)
        
        # Sort by frequency
        sorted_suggestions = sorted(suggestions.items(), key=lambda x: len(x[1]), reverse=True)
        
        return [
            {
                'skill': skill,
                'relevant_for': roles,
                'importance': len(roles)
            }
            for skill, roles in sorted_suggestions[:10]
        ]