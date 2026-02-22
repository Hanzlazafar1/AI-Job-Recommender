# helper.py — Utility functions for AI-Powered Job Recommender System

import fitz  # PyMuPDF
import os
import re
from openai import OpenAI
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()
apify_client =ApifyClient(os.getenv("APIFY_API_TOKEN"))

# ---------------------------
# 1️⃣ Extract Text from Resume
# ---------------------------

def extract_text_from_resume(uploaded_file) -> str:
    """
    Extract text from a PDF resume using PyMuPDF.

    Args:
        uploaded_file: Path to the resume PDF file OR a Streamlit UploadedFile object.

    Returns:
        str: Cleaned extracted text from the resume.
    """
    text = ""

    try:
        # Check if it's a file path string or a Streamlit UploadedFile (which has a read method)
        if isinstance(uploaded_file, str):
            resume_document = fitz.open(uploaded_file)
        else:
            # Streamlit provides a file-like object; read it into a stream
            resume_document = fitz.open(stream=uploaded_file.read(), filetype="pdf")

        for page in resume_document:
            text += page.get_text()

        resume_document.close()

        # Clean extra spaces and newlines
        text = re.sub(r'\s+', ' ', text).strip()

    except Exception as e:
        print(f"Error extracting text from resume: {e}")

    return text


# ---------------------------
# 2️⃣ Send Text to Groq LLM
# ---------------------------

def groq_llm_analyze(text: str, prompt: str) -> str:
    """
    Send text + prompt to Groq LLM and get analysis.
    """
    GROQ_API_KEY = os.getenv("GROK_API_KEY")
    if not GROQ_API_KEY:
        return "❌ Please set GROK_API_KEY in .env file"

    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert HR assistant. Analyze resumes professionally."},
                {"role": "user", "content": f"{prompt}:\n\n{text}"}
            ],
            temperature=0.5,
            max_tokens=1000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"❌ Groq API error: {e}"


def groq_llm_stream(text: str, prompt: str):
    """
    Generator function that streams analysis results from Groq.
    """
    GROQ_API_KEY = os.getenv("GROK_API_KEY")
    if not GROQ_API_KEY:
        yield "❌ Please set GROK_API_KEY"
        return

    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    try:
        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert HR assistant. Analyze resumes professionally."},
                {"role": "user", "content": f"{prompt}:\n\n{text}"}
            ],
            temperature=0.5,
            max_tokens=1000,
            stream=True
        )

        for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    except Exception as e:
        yield f"❌ Stream error: {e}"


# ---------------------------
# 3️⃣ Full Resume Analysis Pipeline
# ---------------------------

def analyze_resume(file_path: str) -> str:
    """
    Complete pipeline: Extract text from a resume PDF and analyze it with Groq LLM.

    Args:
        file_path (str): Path to the resume PDF file.

    Returns:
        str: AI-generated resume analysis with skills, experience, and job recommendations.
    """
    # Step 1: Extract text from resume
    resume_text = extract_text_from_resume(file_path)

    if not resume_text:
        return "❌ Could not extract any text from the resume."

    # Step 2: Send to Groq LLM for analysis
    prompt = (
        "Analyze this resume and provide:\n"
        "1. Key Skills (technical and soft skills)\n"
        "2. Experience Level (entry/mid/senior)\n"
        "3. Suggested Job Roles that match this profile\n"
        "4. Brief Summary of the candidate"
    )

    result = groq_llm_analyze(resume_text, prompt)
    return result


# ---------------------------
# Quick test when run directly
# ---------------------------

if __name__ == "__main__":
    # Test with sample resume
    sample_resume = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sample_resume.pdf")

    if os.path.exists(sample_resume):
        print("📄 Extracting text from resume...")
        text = extract_text_from_resume(sample_resume)
        print(f"✅ Extracted {len(text)} characters\n")

        print("🤖 Analyzing resume with Groq LLM...")
        analysis = analyze_resume(sample_resume)
        print(f"\n{analysis}")
    else:
        print(f"❌ Sample resume not found at: {sample_resume}")

 