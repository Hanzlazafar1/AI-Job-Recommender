import streamlit as st
from src.helper import extract_text_from_resume, groq_llm_analyze
from src.job_api import fetch_linked_jobs, fetch_indeed_jobs

# Page Configuration
st.set_page_config(page_title="AI Job Recommender System", page_icon="🤖", layout="wide")

# App Header
st.title("🤖 AI Job Recommender System")
st.markdown("Upload your resume and get AI-powered analysis along with direct job recommendations from LinkedIn and Indeed.")

# Upload resume
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    # Get the file name for display
    file_name = uploaded_file.name
    
    # Use a container for analysis results
    analysis_container = st.container()
    
    with st.spinner(f"Analyzing {file_name}..."):
        # Step 1: Extract text
        resume_text = extract_text_from_resume(uploaded_file)
        
        if not resume_text:
            st.error("❌ Failed to extract text from the PDF. Please ensure it's a valid PDF file.")
        else:
            # Step 2: Show Analysis Results
            with analysis_container:
                st.markdown("---")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### 📝 Resume Summary")
                    try:
                        summary = groq_llm_analyze(resume_text, "Summarize this resume, highlight the key skills, education and experience")
                        st.markdown(f'<div style="background-color:#fefefe; padding:20px; border-radius:10px; border: 1px solid #ddd; color:#1f1f1f; margin-bottom:20px;">{summary}</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Error generating summary: {e}")

                with col2:
                    st.markdown("### 🎯 Key Skills & Gaps")
                    try:
                        skills_analysis = groq_llm_analyze(resume_text, "Analyze the resume and highlight the missing skills, certifications and experience needed for better job opportunities")
                        st.markdown(f'<div style="background-color:#f0f7ff; padding:20px; border-radius:10px; border: 1px solid #ddd; color:#1f1f1f; margin-bottom:20px;">{skills_analysis}</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Error analyzing skills: {e}")

                st.markdown("### 🚀 Future Roadmap")
                try:
                    roadmap = groq_llm_analyze(resume_text, "Based on the resume, suggest a future roadmap to improve this person's career prospects (skills to learn, certification needed, industry exposure)")
                    st.markdown(f'<div style="background-color:#f6fdf9; padding:20px; border-radius:10px; border: 1px solid #ddd; color:#1f1f1f;">{roadmap}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Error generating roadmap: {e}")

            st.success("✅ Analysis Complete!")
            
            # Step 3: Job Recommendations
            st.markdown("---")
            st.header("🔍 Recommended Jobs")
            
            # Extract search keyword
            try:
                with st.spinner("Finding best job titles for you..."):
                    job_title_query = groq_llm_analyze(resume_text, "Extract the most relevant job title this person should search for. Return ONLY the job title, nothing else.")
                    search_query = job_title_query.strip().replace('"', '')
                
                st.write(f"Searching for: **{search_query}** in **Pakistan**")
                
                col_l, col_i = st.columns(2)
                
                with col_l:
                    st.markdown("#### 🔵 LinkedIn Jobs")
                    with st.spinner("Fetching jobs from LinkedIn..."):
                        try:
                            linked_jobs = fetch_linked_jobs(search_query, location="Pakistan", rows=5)
                            if linked_jobs:
                                for job in linked_jobs:
                                    st.markdown(f"**[{job.get('title', 'No Title')}]({job.get('jobUrl', '#')})**")
                                    st.write(f"{job.get('companyName', 'Unknown')} • {job.get('location', 'Pakistan')}")
                                    st.markdown("---")
                            else:
                                st.warning("No LinkedIn jobs found.")
                        except Exception as e:
                            st.error(f"Failed to fetch LinkedIn jobs: {e}")

                with col_i:
                    st.markdown("#### 🟠 Indeed Jobs")
                    with st.spinner("Fetching jobs from Indeed..."):
                        try:
                            indeed_jobs = fetch_indeed_jobs(search_query, location="Pakistan", rows=5)
                            if indeed_jobs:
                                for job in indeed_jobs:
                                    title = job.get('title') or job.get('jobTitle') or 'No Title'
                                    company = job.get('company') or job.get('companyName') or 'Unknown'
                                    url = job.get('url') or job.get('jobUrl') or '#'
                                    st.markdown(f"**[{title}]({url})**")
                                    st.write(f"{company} • {job.get('location', 'Pakistan')}")
                                    st.markdown("---")
                            else:
                                st.warning("No Indeed jobs found.")
                        except Exception as e:
                            st.error(f"Failed to fetch Indeed jobs: {e}")
            except Exception as e:
                st.error(f"Failed to determine job title for search: {e}")
else:
    st.info("👋 Please upload your resume PDF to begin the analysis and find job recommendations.")
