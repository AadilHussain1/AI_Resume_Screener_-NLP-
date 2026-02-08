## AI Powered Resume Screening System (NLP + BERT)

AN **AI-driven Resume Screening System** that automatically analyzes, scores, and ranks resumes against a job Description using ***Natural Language Processing (NLP)*** and ***Sentence-BERT***.
The system helps recruiters reduce mannual effort, bias and time in shortlisting candidates.

## Features
    1. Upload Job Description (PDF/DOCX/TXT)
    2. Upload multiple resumes (PDF/DOCX)
    3. Semantic similarity using Sentence-BERT
    4. ATS Score (0-100) calculation
    5. Skill extraction and skill gap analysis
    6. Automatic resume ranking
    7. Explainable results (missing skills)
    8. Download resukts as CSV
    9. Interactive Streamlit UI

## Tech Stack
* Programming Language: Python 3.10
* Frontend: Streamlit
* NLP & AI:
      * Sentence-Transformer (BERT)
      * spaCy
      * Scikit-learn
* File Processing: pdfplumber, python-docx
* Data Handling: Pandas, Numpy

## System Architecture
Resume / Job Description
        ↓
Text Extraction
        ↓
Text Preprocessing (spaCy)
        ↓
Sentence-BERT Embeddings
        ↓
Cosine Similarity
        ↓
ATS Scoring & Ranking
        ↓
Results Dashboard

## Project Structure

AI_CV_Screener/
│
├── app.py
├── requirements.txt
├── README.md
│
├── nlp/
│   ├── preprocess.py
│   ├── similarity.py
│   └── skills.py
│
├── utils/
│   ├── file_reader.py
│   ├── scoring.py
│   └── explain.py
│
├── assets/
│   └── skills_list.txt
│
└── outputs/
    └── resume_screening_results.csv

## Installation & Setup
**Clone the Repository**
git clone https://github.com/AadilHussain1/AI_Resume_Screener_-NLP-.git
cd AI-Resume-Screener

**Create Virtual Environment (Optional but Recommended)**
python -m venv venv
venv\Scripts\activate

**Install Dependencies**
pip install -r requirements.txt

**Install spaCy Model**
python -m spacy download en_core_web_sm

**Run the Application**
streamlit run app.py

## How to Use
1. Upload a Job Description
2. Upload one or more Resumes
3. Click Analyze Resumes
4. View:
   * Similarity Score
   * SKill Match %
   * ATS Score
   * Explanation
5. Download result as CSV

## ATS Scoring Logic

*ATS Score = 0.6 * Semantic Similarity + 0.4 * Skill Match Percentage*

## Why No Dataset?
* Uses **pre-trained Sentence-BERT**
* Performes **zero-shot-semantic matching**
* No resume data stored --> **privacy-preserving**
* Industry-aligned ATS approach

## Author
***Aadil Hussain***
Github: https://github.com/AadilHussain1
