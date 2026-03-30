\# AI Resume Intelligence Platform



An end-to-end AI-powered resume analysis system that ingests real PDF resumes, extracts unstructured content, and performs explainable job matching using NLP and backend APIs.



\## 🚀 Features

\- PDF resume upload and text extraction

\- Semantic resume–job matching using Sentence-BERT

\- Weighted scoring (semantic relevance, skills, experience)

\- Explainable AI output with skill and score breakdowns

\- Production-ready FastAPI backend with Swagger docs



\## 🧠 Tech Stack

\- Backend: FastAPI, Python

\- NLP: Sentence-BERT, scikit-learn

\- PDF Processing: pdfplumber

\- APIs: REST, OpenAPI (Swagger)



\## 📦 Setup Instructions



```bash

git clone https://github.com/your-username/ai-resume-matcher.git

cd ai-resume-matcher

python -m venv venv

source venv/bin/activate  # Windows: venv\\Scripts\\activate

pip install -r requirements.txt

python -m uvicorn main:app --reload


OpenAPI Docs:
http://127.0.0.1:8000/docs


API Endpoints

POST /upload-resume – Upload a resume PDF and extract text

POST /analyze-resume – End-to-end resume analysis from PDF input

POST /match – JSON-based resume matching (bulk/automation)



Future Enhancements

Web-based frontend for resume analysis

Automatic experience extraction from resumes

Database-backed analysis history

Cloud deployment and scalability improvements

