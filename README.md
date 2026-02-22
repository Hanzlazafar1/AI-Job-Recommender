# AI-Powered Job Recommender System 🤖

An advanced AI-powered system designed to analyze resumes, identify skill gaps, and provide real-time job recommendations from LinkedIn and Indeed.

## 🚀 Features

- **Resume Analysis:** Extracts text from PDF resumes and provides a comprehensive summary using Groq LLM.
- **Skill Gap Identification:** Analyzes your resume against industry standards to find missing skills and certifications.
- **Career Roadmap:** Generates a personalized future roadmap to help you achieve your career goals.
- **Job Recommendations:** Fetches live job listings from LinkedIn and Indeed based on your profile.
- **Dual Interface:** Comes with both a FastAPI-powered web interface and a Streamlit dashboard.

## 🛠️ Tech Stack

- **Backend:** FastAPI, Python
- **Frontend:** Vanilla JS, CSS, HTML
- **LLM:** Groq API (Llama3/Mixtral)
- **Dashboard:** Streamlit
- **PDF Processing:** PyMuPDF / PDFMiner

## 📋 Prerequisites

- Python 3.10+
- Groq API Key

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd AI-Powered-Job-Recommender-System
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_api_key_here
   ```

## 🏃 Running the Application

### Option 1: FastAPI Web Interface
```bash
python app.py
```
Visit `http://localhost:8000` in your browser.

### Option 2: Streamlit Dashboard
```bash
streamlit run main.py
```

## 📄 License
This project is licensed under the MIT License.
