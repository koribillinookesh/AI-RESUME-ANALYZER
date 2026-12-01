# AI-Powered Resume Analyzer & Job Match Engine

A Streamlit app that parses PDF/DOCX/TXT resumes, compares skills and keywords against a job description, and creates an interactive match report with skill gaps and recommendations.


## Features
- Upload PDF, DOCX, or TXT resume
- Paste a target job description and job title
- Resume text extraction
- Skill extraction and match/missing skills list
- Compatibility score and skill coverage chart
- Strengths and actionable suggestions
- Download report as JSON
- **Local keyword mode** runs without an API key
- **LangChain + OpenAI mode** uses few-shot examples and structured JSON output (optional)

> The match score is a heuristic estimate, not a hiring decision or guarantee. Skill recognition is limited by the configured vocabulary and the resume's wording.


## Run locally

1. Install Python 3.10+.
2. Clone/download this repository and open a terminal inside its folder.
3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
5. Optional AI mode: copy `.env.example` to `.env`, then add your OpenAI API key.
6. Start the app:

   ```bash
   streamlit run app.py
   ```
7. Open the local URL shown in the terminal (usually http://localhost:8501).

## GitHub upload

Create a new GitHub repository, then upload these project files/folders (or push using Git):

```bash
git init
git add .
git commit -m "Initial commit: AI Resume Analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AI-Resume-Analyzer.git
git push -u origin main
```

Do **not** upload `.env` or your API key.

## Project structure

```text
AI-Resume-Analyzer/
├── app.py
├── src/
│   ├── __init__.py
│   └── analyzer.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Tech stack
Python · Streamlit · LangChain · OpenAI API (optional) · Plotly · PyPDF · python-docx
