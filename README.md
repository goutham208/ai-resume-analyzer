# 🤖 AI Resume Analyzer

A production-style AI Resume Analyzer built with **FastAPI**, **Natural Language Processing (NLP)**, and **Google Gemini**.

The application analyzes a candidate's resume against a job description using both traditional NLP techniques and modern Generative AI. It provides ATS scoring, semantic similarity, skill gap analysis, and AI-powered resume feedback.

---

# 🚀 Features

* 📄 Resume Parsing
* 💼 Job Description Analysis
* 🧹 Text Preprocessing
* 🏷️ Skill Extraction
* 📊 TF-IDF Similarity
* 🧠 Gemini Semantic Similarity (Embeddings)
* ✅ Skill Matching
* 🎯 ATS Score Calculation
* 🤖 AI Resume Review using Gemini
* 🏗️ Modular Service-Oriented Architecture

---

# 🛠️ Tech Stack

### Backend

* Python 3
* FastAPI
* Uvicorn

### AI & NLP

* Google Gemini
* Google Gemini Embeddings
* Scikit-learn
* TF-IDF Vectorizer

### Data Processing

* PyPDF2
* python-docx

### Validation

* Pydantic

---

# 📂 Project Structure

```text
app/
│
├── api/
│
├── core/
│   ├── config.py
│   └── gemini.py
│
├── models/
│
├── services/
│   ├── analysis.py
│   ├── ats_score.py
│   ├── embedding.py
│   ├── matcher.py
│   ├── preprocessing.py
│   ├── reviewer.py
│   ├── similarity.py
│   └── skill_extractor.py
│
├── main.py
│
└── requirements.txt
```

---

# ⚙️ Workflow

```text
Resume
      │
      ▼
Resume Parsing
      │
      ▼
Text Preprocessing
      │
      ▼
Skill Extraction
      │
      ├──────────────┐
      ▼              ▼
TF-IDF        Gemini Embeddings
      │              │
      └──────┬───────┘
             ▼
      Skill Matching
             ▼
        ATS Score
             ▼
     Gemini Resume Review
```

---

## 🏗️ System Architecture

```mermaid
flowchart TD

A[Resume Upload] --> B[Resume Parser]
B --> C[Text Preprocessing]

D[Job Description] --> E[Text Preprocessing]

C --> F[Skill Extraction]
E --> G[Skill Extraction]

C --> H[TF-IDF Similarity]
E --> H

C --> I[Gemini Embeddings]
E --> I

F --> J[Skill Matcher]
G --> J

H --> K[ATS Score]
J --> K

K --> L[Gemini Resume Reviewer]

L --> M[API Response]
```

# 📡 API Endpoints

## Resume Parsing

```http
POST /analyze/parse
```

Uploads and parses a resume.

---

## Job Description Analysis

```http
POST /analyze/job-description
```

Extracts required skills from a job description.

---

## Resume Matching

```http
POST /analyze/match
```

Returns:

* TF-IDF Similarity
* Semantic Similarity
* ATS Score
* Matched Skills
* Missing Skills
* Extra Skills
* AI Resume Review

---

# 📌 Sample Response

```json
{
  "tfidf_similarity": 54.47,
  "semantic_similarity": 86.46,
  "ats_score": 71.79,
  "matched_skills": [
    "Docker",
    "FastAPI",
    "Git",
    "Python",
    "SQL"
  ],
  "missing_skills": [
    "AWS"
  ],
  "extra_skills": [],
  "ai_review": "Professional AI-generated feedback..."
}
```

---

# 🧠 Key Concepts Demonstrated

* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Cosine Similarity
* Semantic Search
* Embeddings
* Prompt Engineering
* Google Gemini API
* FastAPI REST APIs
* Modular Software Architecture
* Service Layer Design
* API Validation
* Dependency Separation

---

# ▶️ Installation

Clone the repository.

```bash
git clone <repository-url>
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file and add:

```text
GOOGLE_API_KEY=your_api_key_here
```

Run the application.

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

# 🎯 Learning Outcomes

This project demonstrates:

* Classical NLP techniques
* Semantic search using embeddings
* AI-powered resume analysis
* FastAPI backend development
* Clean software architecture
* Production-style service organization

---

# 📄 License

This project is released under the MIT License.

---

# 👨‍💻 Author

**Goutham Kumar**

Aspiring Generative AI Engineer focused on building practical AI applications using LLMs, NLP, FastAPI, RAG, and AI Agents.
