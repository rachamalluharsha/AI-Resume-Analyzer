# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

# ResumeAI – AI-Powered Resume Analyzer & Job Matcher

ResumeAI is an AI-powered web application that analyzes resumes, extracts technical skills, and evaluates how closely a candidate's resume matches a given job description.

## Features

- Upload resumes in PDF and DOCX formats.
- Extract resume text automatically.
- Identify technical skills using NLP-based keyword matching.
- Calculate semantic similarity between resumes and job descriptions.
- Display matched and missing skills.
- Generate personalized improvement recommendations.
- Download professional PDF analysis reports.

## Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- Uvicorn

### AI and Machine Learning
- Sentence Transformers
- all-MiniLM-L6-v2
- Scikit-learn
- Cosine Similarity

### Resume Processing
- PyMuPDF
- Python-docx

## Project Structure

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── main.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── matching_engine.py
│   ├── ai_recommendations.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Start the Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend API:
http://127.0.0.1:8000

API Documentation:
http://127.0.0.1:8000/docs

### 3. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:
http://localhost:5173

## How It Works

1. Candidate uploads a resume.
2. The application extracts text from the document.
3. Technical skills are identified.
4. Sentence Transformers generate semantic embeddings.
5. Cosine similarity estimates resume-to-job-description similarity.
6. The application identifies matched and missing skills.
7. Personalized recommendations and a PDF report are generated.

## Future Enhancements

- User authentication and profile management.
- Resume scoring improvements.
- Job recommendations based on candidate skills.
- AI-powered resume improvement suggestions.
- Resume history and analytics dashboard.

## Disclaimer

The match score is an automated similarity estimate, not a probability of getting hired. Results depend on the text and skills detected in the uploaded resume and job description.
cat > README.md <<'EOF'
# AI Resume Analyzer & Job Matcher

An AI-powered web application that analyzes resumes and compares candidate skills with job descriptions.

## Features
- Upload resumes in PDF or DOCX format.
- Extract resume text automatically.
- Identify technical skills.
- Calculate semantic similarity between resumes and job descriptions.
- Identify matched and missing skills.
- Generate personalized improvement recommendations.
- Download an analysis report as a PDF.

## Technology Stack

### Backend
- Python
- FastAPI
- Sentence Transformers
- Scikit-learn
- PyMuPDF
- python-docx

### Frontend
- React
- Vite
- JavaScript
- CSS

## Project Structure

```text
AI-Resume-Analyzer/
├── backend/
│   ├── main.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── matching_engine.py
│   ├── ai_recommendations.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   └── package.json
└── README.md
