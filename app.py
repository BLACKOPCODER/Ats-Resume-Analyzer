# app.py

import streamlit as st
import sys
import os
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.file_handler import FileHandler
from src.resume_parser import ResumeParser
from src.ats_scorer import ATSScorer
from src.job_matcher import JobMatcher
from src.error_detector import ErrorDetector

# Page configuration
st.set_page_config(
    page_title="ATS Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .score-excellent {
        color: #28a745;
        font-weight: bold;
    }
    .score-good {
        color: #17a2b8;
        font-weight: bold;
    }
    .score-average {
        color: #ffc107;
        font-weight: bold;
    }
    .score-poor {
        color: #dc3545;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analyzed' not in st.session_state:
    st.session_state.analyzed = False
    st.session_state.results = None

def main():
    """Main application function."""
    
    # Header
    st.markdown('<div class="main-header">📄 ATS Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Optimize your resume for Applicant Tracking Systems</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("📋 About")
        st.info("""
        This tool analyzes your resume and provides:
        
        ✅ **ATS Compatibility Score**
        
        ✅ **Job Role Recommendations**
        
        ✅ **Detailed Feedback**
        
        ✅ **Improvement Suggestions**
        
        Upload your resume to get started!
        """)
        
        st.header("📊 Features")
        st.write("- Resume parsing and analysis")
        st.write("- ATS score calculation")
        st.write("- Job role matching")
        st.write("- Error detection")
        st.write("- Keyword optimization")
    
    # Main content
    uploaded_file = st.file_uploader(
        "Upload your resume (PDF or DOCX)",
        type=['pdf', 'docx', 'doc'],
        help="Upload your resume in PDF or DOCX format"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([2, 1])
        
        with col2:
            analyze_button = st.button("🔍 Analyze Resume", type="primary", use_container_width=True)
        
        if analyze_button:
            with st.spinner("Analyzing your resume..."):
                try:
                    # Extract text from file
                    file_handler = FileHandler()
                    resume_text = file_handler.extract_text(uploaded_file)
                    
                    # Parse resume
                    parser = ResumeParser()
                    parsed_data = parser.parse(resume_text)
                    
                    # Calculate ATS score
                    scorer = ATSScorer()
                    score_data = scorer.calculate_score(parsed_data)
                    
                    # Match job roles
                    job_matcher = JobMatcher()
                    job_matches = job_matcher.find_matching_roles(parsed_data, top_n=25)
                    skill_suggestions = job_matcher.suggest_skills_to_add(parsed_data)
                    
                    # Detect errors and issues
                    error_detector = ErrorDetector()
                    error_analysis = error_detector.analyze_resume(parsed_data)
                    priority_improvements = error_detector.get_priority_improvements(error_analysis)
                    
                    # Store results in session state
                    st.session_state.analyzed = True
                    st.session_state.results = {
                        'parsed_data': parsed_data,
                        'score_data': score_data,
                        'job_matches': job_matches,
                        'skill_suggestions': skill_suggestions,
                        'error_analysis': error_analysis,
                        'priority_improvements': priority_improvements
                    }
                    
                    st.success("✅ Analysis complete!")
                    
                except Exception as e:
                    st.error(f"Error analyzing resume: {str(e)}")
                    st.stop()
    
    # Display results
    if st.session_state.analyzed and st.session_state.results:
        display_results(st.session_state.results)

def display_results(results):
    """Display analysis results."""
    
    st.markdown("---")
    st.header("📊 Analysis Results")
    
    # Create tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎯 ATS Score",
        "💼 Job Matches",
        "🔍 Detailed Analysis",
        "⚠️ Issues & Suggestions",
        "📈 Statistics"
    ])
    
    # Tab 1: ATS Score
    with tab1:
        display_ats_score(results['score_data'], results['parsed_data'])
    
    # Tab 2: Job Matches
    with tab2:
        display_job_matches(results['job_matches'], results['skill_suggestions'])
    
    # Tab 3: Detailed Analysis
    with tab3:
        display_detailed_analysis(results['parsed_data'])
    
    # Tab 4: Issues & Suggestions
    with tab4:
        display_issues_suggestions(results['error_analysis'], results['priority_improvements'])
    
    # Tab 5: Statistics
    with tab5:
        display_statistics(results['parsed_data'], results['score_data'])

def display_ats_score(score_data, parsed_data):
    """Display ATS score with visualizations."""
    
    total_score = score_data['total_score']
    rating = score_data['rating']
    
    # Score display
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # Create gauge chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=total_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "ATS Score", 'font': {'size': 24}},
            delta={'reference': 70},
            gauge={
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "darkblue"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 40], 'color': '#ffcccc'},
                    {'range': [40, 60], 'color': '#fff4cc'},
                    {'range': [60, 80], 'color': '#ccf0ff'},
                    {'range': [80, 100], 'color': '#ccffcc'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 70
                }
            }
        ))
        
        fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.metric("Rating", rating)
        st.metric("Max Score", "100")
    
    with col3:
        interpretation = {
            'Excellent': '🟢',
            'Good': '🔵',
            'Average': '🟡',
            'Needs Improvement': '🔴'
        }
        st.metric("Status", interpretation.get(rating, ''))
        st.metric("Percentile", f"{int(total_score)}%")
    
    st.markdown("---")
    
    # Score breakdown
    st.subheader("Score Breakdown")
    
    scores = score_data['scores']
    
    # Create bar chart
    score_df = pd.DataFrame({
        'Category': list(scores.keys()),
        'Score': list(scores.values())
    })
    
    fig = px.bar(
        score_df,
        x='Category',
        y='Score',
        title='Score by Category',
        color='Score',
        color_continuous_scale=['red', 'yellow', 'green']
    )
    fig.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed scores
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Keywords Score", f"{scores['keywords']:.1f}/100")
        st.metric("Structure Score", f"{scores['structure']:.1f}/100")
    
    with col2:
        st.metric("Sections Score", f"{scores['sections']:.1f}/100")
        st.metric("Contact Info Score", f"{scores['contact_info']:.1f}/100")
    
    with col3:
        st.metric("Experience Score", f"{scores['experience']:.1f}/100")
        st.metric("Education Score", f"{scores['education']:.1f}/100")

def display_job_matches(job_matches, skill_suggestions):
    """Display job role recommendations."""
    
    st.subheader("🎯 Recommended Job Roles")
    st.write("Based on your skills and experience, here are the top matching job roles:")
    
    for i, match in enumerate(job_matches, 1):
        with st.expander(f"{i}. {match['title']} - {match['match_score']:.1f}% Match", expanded=(i==1)):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Match Details:**")
                st.write(f"- Overall Match: {match['match_score']:.1f}%")
                st.write(f"- Matched Keywords: {match['matched_keywords']}/{match['total_keywords']}")
                st.write(f"- Matched Skills: {match['matched_skills']}/{match['total_skills']}")
            
            with col2:
                st.write("**Key Requirements:**")
                if match['job_keywords']:
                    st.write("Keywords: " + ", ".join(match['job_keywords']))
                if match['job_skills']:
                    st.write("Skills: " + ", ".join(match['job_skills']))
    
    st.markdown("---")
    st.subheader("💡 Suggested Skills to Add")
    
    if skill_suggestions:
        for suggestion in skill_suggestions[:5]:
            with st.container():
                st.write(f"**{suggestion['skill']}**")
                st.write(f"Relevant for: {', '.join(suggestion['relevant_for'])}")
                st.progress(min(suggestion['importance'] / len(job_matches), 1.0))
    else:
        st.info("Your resume already has great skill coverage!")

def display_detailed_analysis(parsed_data):
    """Display detailed resume analysis."""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📧 Contact Information")
        if parsed_data['contact_info']['email']:
            st.success(f"✅ Email: {parsed_data['contact_info']['email']}")
        else:
            st.error("❌ Email not found")
        
        if parsed_data['contact_info']['phone']:
            st.success(f"✅ Phone: {parsed_data['contact_info']['phone']}")
        else:
            st.warning("⚠️ Phone not found")
    
    with col2:
        st.subheader("📄 Resume Sections")
        sections = parsed_data['sections']
        for section, present in sections.items():
            if present:
                st.success(f"✅ {section.title()}")
            else:
                st.error(f"❌ {section.title()}")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔧 Technical Skills")
        if parsed_data['skills']['technical']:
            for skill in parsed_data['skills']['technical']:
                st.write(f"• {skill}")
        else:
            st.info("No technical skills detected")
    
    with col2:
        st.subheader("🤝 Soft Skills")
        if parsed_data['skills']['soft']:
            for skill in parsed_data['skills']['soft']:
                st.write(f"• {skill}")
        else:
            st.info("No soft skills detected")
    
    st.markdown("---")
    
    st.subheader("🏢 Organizations Mentioned")
    if parsed_data['entities']['organizations']:
        st.write(", ".join(set(parsed_data['entities']['organizations'][:10])))
    else:
        st.info("No organizations detected")
    
    st.subheader("✍️ Action Verbs Found")
    if parsed_data['action_verbs']:
        st.write(", ".join(parsed_data['action_verbs'][:20]))
    else:
        st.warning("No action verbs detected - consider adding strong action verbs!")

def display_issues_suggestions(error_analysis, priority_improvements):
    """Display issues and suggestions."""
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Critical Issues", error_analysis['total_issues'], 
                 delta=None, delta_color="inverse")
    
    with col2:
        st.metric("Suggestions", error_analysis['total_suggestions'])
    
    with col3:
        st.metric("Warnings", error_analysis['total_warnings'])
    
    st.markdown("---")
    
    # Priority improvements
    st.subheader("🎯 Priority Improvements")
    
    if priority_improvements:
        for improvement in priority_improvements:
            item = improvement['item']
            category = improvement['category']
            
            if category == 'Critical Issue':
                with st.container():
                    st.error(f"**{category}:** {item['message']}")
                    st.write(f"💡 {item['suggestion']}")
            elif category == 'Important Suggestion':
                with st.container():
                    st.warning(f"**{category}:** {item['message']}")
                    st.write(f"💡 {item['suggestion']}")
            else:
                with st.container():
                    st.info(f"**{category}:** {item['message']}")
                    st.write(f"💡 {item['suggestion']}")
    else:
        st.success("🎉 No critical issues found!")
    
    st.markdown("---")
    
    # All issues
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⚠️ All Issues")
        if error_analysis['issues']:
            for issue in error_analysis['issues']:
                severity_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}
                st.write(f"{severity_emoji[issue['severity']]} {issue['message']}")
        else:
            st.success("No issues found!")
    
    with col2:
        st.subheader("💡 All Suggestions")
        if error_analysis['suggestions']:
            for suggestion in error_analysis['suggestions']:
                st.write(f"• {suggestion['message']}")
        else:
            st.success("Resume looks good!")

def display_statistics(parsed_data, score_data):
    """Display resume statistics."""
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Words", parsed_data['word_count'])
    
    with col2:
        st.metric("Total Skills", len(parsed_data['skills']['all']))
    
    with col3:
        st.metric("Action Verbs", parsed_data['action_verbs_count'])
    
    with col4:
        st.metric("Sections Present", sum(parsed_data['sections'].values()))
    
    st.markdown("---")
    
    # Skills distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Skills Distribution")
        skills_data = pd.DataFrame({
            'Type': ['Technical', 'Soft'],
            'Count': [len(parsed_data['skills']['technical']), len(parsed_data['skills']['soft'])]
        })
        
        fig = px.pie(skills_data, values='Count', names='Type', title='Skills by Type')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Section Completeness")
        sections_data = pd.DataFrame({
            'Section': list(parsed_data['sections'].keys()),
            'Present': [1 if v else 0 for v in parsed_data['sections'].values()]
        })
        
        fig = px.bar(sections_data, x='Section', y='Present', title='Sections Present')
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()

#powershell -NoLogo -NoProfile -ExecutionPolicy Bypass -Command ". .\.venv\Scripts\Activate.ps1; streamlit run app.py --server.port 8502 --server.headless true"