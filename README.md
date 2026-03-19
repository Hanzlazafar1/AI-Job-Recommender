# Hire Wire 🚀

**Hire Wire** is an advanced AI-powered career assistant and job recommender system. It leverages a powerful Multi-Agent pipeline to deeply analyze your resume, identify skill gaps, provide an actionable career roadmap, and fetch real-time job recommendations using data from LinkedIn and Indeed.

## ✨ Features

- **Multi-Agent AI Pipeline:** Uses 5 specialized agents (Parser, Skills, Coach, Jobs, Cover Letter) powered by LangGraph to process and analyze your career profile.
- **Smart Resume Parsing:** Extracts text from PDF resumes and provides a comprehensive professional summary.
- **Skill Gap Identification:** Evaluates your resume exactly like a recruiter to highlight existing skills, pinpoint missing ones (both critical and recommended), and identify your strengths and weaknesses.
- **Personalized Career Roadmap:** Generates a custom step-by-step roadmap to help you achieve your desired career goals and become market-ready.
- **Live Job Recommendations:** Automatically determines your optimal job title and fetches live, real-time job listings from **LinkedIn** and **Indeed**.
- **Automated Cover Letters:** Uses AI to generate a highly tailored cover letter based on your resume and target jobs.
- **Dual Interface:** Comes with both a sleek FastAPI-powered web interface and a fallback Streamlit dashboard.

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **AI / LLMs:** Groq API (Llama 3 / Mixtral), LangGraph (Multi-Agent framework)
- **Frontend:** HTML, CSS, Vanilla JS
- **Dashboard:** Streamlit
- **Document Processing:** PyMuPDF / PDFMiner

## 📋 Prerequisites

Before you begin, ensure you have met the following requirements:
- **Python 3.10+** installed on your machine.
- A **Groq API Key** (You can get one from the [Groq Console](https://console.groq.com/)).

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Hire-Wire.git
   cd Hire-Wire


Running the Application

python app.py
