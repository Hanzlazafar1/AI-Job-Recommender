 
# 🤖 AI-Powered Job Recommender System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Version" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Groq%20Cloud-Llama_3.3_70B-F55036?style=for-the-badge&logo=groq&logoColor=white" alt="Groq Llama 3.3" />
  <img src="https://img.shields.io/badge/Apify-Web_Scraping-00A65A?style=for-the-badge&logo=apify&logoColor=white" alt="Apify" />
  <img src="https://img.shields.io/badge/PyMuPDF-PDF_Parsing-2C3E50?style=for-the-badge" alt="PyMuPDF" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License" />
</p>

<p align="center">
  <strong>An end-to-end intelligent career accelerator that bridges the gap between candidate resumes and real-world job markets using state-of-the-art LLMs and live multi-platform job scraping.</strong>
</p>

<p align="center">
  <a href="#-key-features">Key Features</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-project-structure">Project Structure</a> •
  <a href="#-getting-started">Getting Started</a> •
  <a href="#-dual-interface-usage">Running the App</a> •
  <a href="#-api-reference">API Reference</a> •
  <a href="#-author">Author</a>
</p>

---

## 📌 Executive Summary

The **AI-Powered Job Recommender System** is a next-generation career intelligence platform. Traditional job hunting requires candidates to manually review their resumes, guess matching job titles, search across fragmented platforms, and figure out what skills they lack.

This solution completely automates that workflow:
1. **Parses & Ingests** candidate resumes in PDF format with high fidelity using **PyMuPDF**.
2. **Conducts Deep Profile Analysis** via **Meta Llama 3.3 70B Versatile** hosted on **Groq Cloud's ultra-low latency LPU engine**, delivering:
   - Concise executive summary of skills, experience, and education.
   - Rigorous gap analysis revealing missing skills, certifications, and industry requirements.
   - Forward-looking strategic career roadmap for long-term growth.
3. **Derives Exact Market Target Roles** by extracting the optimal search keywords tailored to the candidate's exact profile.
4. **Dispatches Real-Time Scrapers** via **Apify Actors** to query live job opportunities across **LinkedIn** and **Indeed**.
5. **Presents Insights Across Two Frontends**:
   - A modern **Glassmorphism Web UI** driven by **FastAPI**, HTML5, CSS3, and JavaScript.
   - An interactive data science dashboard built with **Streamlit**.

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| 📄 **Intelligent PDF Parsing** | High-performance text extraction with clean whitespace normalization using PyMuPDF (`fitz`), handling complex document layouts. |
| ⚡ **Ultra-Fast LLM Reasoning** | Harnesses **Llama 3.3 70B Versatile** on **Groq LPUs** for sub-second analysis generations. |
| 📝 **Comprehensive Profile Synthesis** | Synthesizes complex career histories into structured summaries highlighting core proficiencies. |
| 🎯 **Skill & Gap Intelligence** | Uncovers hidden skill deficits and pinpoint certifications needed to qualify for higher-tier roles. |
| 🚀 **Actionable Career Roadmaps** | Provides step-by-step guidance on tech stacks to learn, certifications to target, and industry exposure to seek. |
| 🔍 **Automated Search Query Derivation** | Automatically infers the single most relevant and competitive job title without requiring manual candidate input. |
| 🌐 **Live LinkedIn & Indeed Scrapers** | Integrates dedicated **Apify actors** utilizing residential proxy rotation to fetch fresh, real-time job openings directly from LinkedIn and Indeed. |
| 🎨 **Dual-Mode Frontend Architecture** | Choose between an ultra-modern, glassmorphic dark-themed SPA (FastAPI) or a rapid-deployment analytical dashboard (Streamlit). |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Client["Client Tier"]
        UI1["Modern Glassmorphism Web App\n(HTML5 / CSS3 / Vanilla JS)"]
        UI2["Streamlit Interactive Dashboard\n(Streamlit UI)"]
    end

    subgraph Server["Application & API Tier"]
        FastAPI["FastAPI Backend Server\n(app.py)"]
        StreamlitApp["Streamlit Server\n(main.py)"]
    end

    subgraph Core["Core Processing Engine (src/)"]
        PDF["PDF Ingestion\nPyMuPDF (fitz)"]
        LLM["AI Analysis Engine\nGroq Cloud (Llama 3.3 70B)"]
        Scraper["Job Scraper Engine\nApify Client"]
    end

    subgraph External["External APIs & Services"]
        GroqAPI["Groq LPU Inference API\n(llama-3.3-70b-versatile)"]
        LinkedIn["LinkedIn Jobs Actor\n(Apify: BHzefUZlZRKWxkTck)"]
        Indeed["Indeed Jobs Actor\n(Apify: MXLpngmVpE8WTESQr)"]
    end

    UI1 -->|POST /api/analyze| FastAPI
    UI2 -->|Upload PDF| StreamlitApp

    FastAPI --> PDF
    StreamlitApp --> PDF

    PDF -->|Clean Resume Text| LLM
    LLM <-->|Fast Inference| GroqAPI

    LLM -->|Extracted Target Role| Scraper
    Scraper <-->|Live Query| LinkedIn
    Scraper <-->|Live Query| Indeed

    LLM -->|Summary, Gaps, Roadmap| FastAPI
    Scraper -->|LinkedIn & Indeed Jobs| FastAPI

    LLM -->|Summary, Gaps, Roadmap| StreamlitApp
    Scraper -->|LinkedIn & Indeed Jobs| StreamlitApp
```

---

## 💻 Tech Stack

### 🧠 Artificial Intelligence & LLM
- **Inference Engine**: [Groq Cloud](https://groq.com/) (Language Processing Units - LPUs)
- **Model**: `llama-3.3-70b-versatile` (Meta Llama 3.3 70-Billion Parameter Model)
- **API Protocol**: OpenAI-compatible Python SDK client

### 🕷️ Data Extraction & Job Scraping
- **PDF Extraction**: [PyMuPDF (`fitz`)](https://github.com/pymupdf/PyMuPDF)
- **Web Scraping Cloud**: [Apify](https://apify.com/) (`apify-client`)
  - **LinkedIn Actor**: `BHzefUZlZRKWxkTck` (Residential proxy-backed scraper)
  - **Indeed Actor**: `MXLpngmVpE8WTESQr` (Location & relevance-tuned scraper)

### ⚙️ Backend & Frameworks
- **FastAPI**: Modern, asynchronous, high-performance web framework
- **Uvicorn**: Lightning-fast ASGI web server implementation
- **Streamlit**: Python web framework for data applications
- **Pydantic**: Data validation and settings management
- **Python-Dotenv**: Secure configuration and environment management

### 🎨 Frontend & Design
- **Vanilla Modern Web**: HTML5, CSS3, Modern JavaScript (ES6+)
- **Design System**: Glassmorphism, animated glowing gradient blobs, responsive grid
- **Markdown Rendering**: [Marked.js](https://marked.js.org/) for dynamic rendering of LLM responses
- **Typography**: Google Fonts (*Outfit*) & FontAwesome icons

---

## 📂 Project Structure

```text
AI-Job-Recommender/
├── frontend/                     # Modern Glassmorphic Web Client
│   ├── index.html                # Responsive semantic HTML5 single-page interface
│   ├── style.css                 # Custom glassmorphic styling, animations & dark UI
│   └── script.js                 # Drag-and-drop, API interactions & DOM rendering
├── src/                          # Core Logic & Integration Modules
│   ├── __init__.py               # Package initializer
│   ├── helper.py                 # PyMuPDF parser & Groq LLM reasoning handlers
│   └── job_api.py                # Apify actor integrations for LinkedIn & Indeed
├── app.py                        # FastAPI application entrypoint & REST API
├── main.py                       # Streamlit dashboard application entrypoint
├── requirements.txt              # Standard pip dependencies
├── pyproject.toml                # Project metadata & UV package configuration
├── uv.lock                       # Deterministic dependency lockfile
├── .env.example                  # Environment variable configuration template
├── .gitignore                    # Git tracking rules
└── README.md                     # Project documentation
```

---

## 🚀 Getting Started

### 📋 Prerequisites

Ensure you have the following installed and configured:
- **Python 3.11+** installed on your system.
- **Groq API Key**: Obtain a free API key from the [Groq Console](https://console.groq.com/keys).
- **Apify API Token**: Sign up and retrieve your personal token from [Apify Integrations](https://console.apify.com/account/integrations).

---

### ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/AI-Job-Recommender.git
   cd AI-Job-Recommender
   ```

2. **Create and activate a virtual environment:**
   - **Using standard `venv`:**
     ```bash
     # Windows
     python -m venv .venv
     .venv\Scripts\activate

     # macOS / Linux
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - **Or using `uv` (recommended for ultra-fast setup):**
     ```bash
     uv venv
     .venv\Scripts\activate   # On Windows
     # or: source .venv/bin/activate on macOS/Linux
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   # Install additional server dependencies for FastAPI:
   pip install fastapi uvicorn python-multipart
   ```
   *Alternatively, if using `uv`:*
   ```bash
   uv sync
   ```

---

### 🔑 Environment Configuration

Create a `.env` file in the root directory by copying the provided `.env.example`:

```bash
cp .env.example .env
```

Open `.env` and fill in your credentials:

```ini
# Groq Cloud API Key
GROK_API_KEY=gsk_your_actual_groq_api_key_here

# Apify Cloud API Token
APIFY_API_TOKEN=apify_api_your_actual_token_here
```

> **Note:** The variable name for Groq is configured as `GROK_API_KEY` in `src/helper.py`. Ensure your key is assigned to this exact variable name.

---

## 🖥️ Dual-Interface Usage

You can run either the **FastAPI Glassmorphic Web App** or the **Streamlit Interactive Dashboard**.

### Option 1: Modern Glassmorphic Web App (FastAPI)

Launch the FastAPI application with Uvicorn:

```bash
python app.py
```
*Or directly via Uvicorn CLI:*
```bash
uvicorn app.py:app --reload --port 8000
```

- 🌐 **Open in browser:** `http://localhost:8000`
- 📑 **Interactive API Docs (Swagger UI):** `http://localhost:8000/docs`

#### How to use:
1. Drag and drop your resume (`.pdf`) into the glowing upload zone.
2. Click **Analyze Resume**.
3. View the generated **Resume Summary**, **Skills & Gap Analysis**, and **Career Roadmap**.
4. Browse live matched job cards from **LinkedIn** and **Indeed** with one-click direct application links!

---

### Option 2: Streamlit Analytical Dashboard

Launch the Streamlit interface:

```bash
streamlit run main.py
```

- 🌐 **Open in browser:** `http://localhost:8501`

#### How to use:
1. Upload your resume PDF through the Streamlit file uploader widget.
2. The system executes the analysis pipeline with real-time spinners.
3. Review your career diagnostics in cleanly partitioned, high-contrast visual cards.

---

## 📡 API Reference

### 📤 Analyze Resume

Extracts resume content, generates LLM career diagnostics, and fetches live job postings from LinkedIn and Indeed.

- **Endpoint:** `POST /api/analyze`
- **Content-Type:** `multipart/form-data`

#### Request:
| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `file` | `binary` (PDF) | Yes | The candidate's resume in `.pdf` format. |

#### Example cURL Request:
```bash
curl -X POST "http://localhost:8000/api/analyze" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@my_resume.pdf"
```

#### Response Structure:
```json
{
  "success": true,
  "analysis": {
    "summary": "### Professional Summary\nExperienced Software Engineer with...",
    "skills": "### Identified Skill Gaps\n- Distributed Systems\n- Kubernetes...",
    "roadmap": "### 12-Month Career Roadmap\n1. Complete AWS Certified Solutions Architect..."
  },
  "jobs": {
    "search_query": "Senior Full Stack Engineer",
    "linkedin": [
      {
        "title": "Senior Software Engineer",
        "companyName": "Tech Innovations Inc.",
        "location": "Pakistan",
        "jobUrl": "https://www.linkedin.com/jobs/view/..."
      }
    ],
    "indeed": [
      {
        "title": "Full Stack Developer",
        "company": "Enterprise Solutions",
        "location": "Pakistan",
        "url": "https://www.indeed.com/viewjob?..."
      }
    ]
  }
}
```

---

## 🔬 Core Module Breakdown

### `src/helper.py`
- `extract_text_from_resume(uploaded_file)`: Intelligently accepts either a file system path string or a file-like stream object, reads all pages via `fitz.open`, extracts text, and sanitizes irregular whitespace.
- `groq_llm_analyze(text, prompt)`: Connects to Groq's high-speed inference endpoints using OpenAI's client wrapper, invoking `llama-3.3-70b-versatile` with custom HR persona system prompts.
- `groq_llm_stream(text, prompt)`: Generator function enabling token streaming for real-time frontend displays.
- `analyze_resume(file_path)`: Standalone CLI testing pipeline.

### `src/job_api.py`
- `fetch_linked_jobs(search_query, location, rows)`: Dispatches an Apify actor task targeting LinkedIn's job directory with residential proxies to prevent rate limiting.
- `fetch_indeed_jobs(search_query, location, rows)`: Dispatches an Apify actor task targeting Indeed listings filtered by country, query, and relevance.

---

## 🗺️ Roadmap & Future Enhancements

- [ ] **Multi-Format Ingestion**: Add support for `.docx`, `.doc`, and plain `.txt` resumes.
- [ ] **Custom Location & Filters**: Enable users to specify custom locations, remote-only flags, and salary filters from the UI.
- [ ] **ATS Resume Score**: Compute real-time ATS (Applicant Tracking System) compatibility scores against targeted job descriptions.
- [ ] **Cover Letter Generator**: Auto-generate personalized cover letters tailored to any selected job recommendation.
- [ ] **Export to PDF/JSON**: Export career roadmap reports as styled downloadable PDFs.

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create! Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

## 👨‍💻 Author

**Hanzla Zafar**
- GitHub: [@your-username](https://github.com/)
- LinkedIn: [Hanzla Zafar](https://linkedin.com/)

<p align="center">
  <sub>Built with ❤️ by Hanzla Zafar — Empowering job seekers through Artificial Intelligence.</sub>
</p>
