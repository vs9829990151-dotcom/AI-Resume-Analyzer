# AI Resume Analyzer & Job Recommendation System

An AI-powered resume analysis and career recommendation system that analyzes resumes, extracts technical skills, evaluates resume quality, recommends suitable job roles, identifies skill gaps, and generates a personalized learning roadmap.

## 🚀 Live Demo

**Streamlit App:**  
https://ai-resume-analyzer-e5qw96dus45khnxxyjdq5o.streamlit.app/

## 📌 Project Overview

The **AI Resume Analyzer & Job Recommendation System** helps students and job seekers analyze their resumes and understand their suitability for different technical career roles.

The application accepts resumes in **PDF and DOCX** formats and performs automated analysis using Python, NLP techniques, and Machine Learning.

### The system performs:

- Resume text extraction
- Technical skill detection
- Resume quality scoring
- Resume section analysis
- ATS-style analysis
- AI/NLP-based job matching
- Skill gap analysis
- Career recommendations
- Personalized learning roadmap
- Resume improvement suggestions

---

## ✨ Key Features

### 📄 Resume Upload

Users can upload resumes in:

- PDF format
- DOCX format

### 🧠 Skill Extraction

The system automatically detects technical skills such as:

- Python
- C / C++
- Java
- JavaScript
- HTML
- CSS
- SQL
- Pandas
- NumPy
- Machine Learning
- Deep Learning
- NLP
- Data Science
- Data Analytics
- Power BI
- Excel
- TensorFlow
- PyTorch
- Git
- GitHub
- Streamlit
- Flask
- Django
- Statistics
- Feature Engineering
- Predictive Modeling

### 📊 Resume Quality Score

The application generates a score out of **100** based on:

- Technical skills
- Important resume sections
- Resume content length
- Contact information

### 📋 Resume Section Analysis

The system checks for important sections including:

- Profile / Summary
- Education
- Experience / Internship
- Projects
- Skills

### 🎯 Job Role Recommendation

The system compares the resume with predefined job profiles and recommends suitable career roles.

Supported roles include:

- Data Scientist
- Data Analyst
- Machine Learning Engineer
- Python Developer
- Data Engineer
- NLP Engineer
- Business Analyst
- Frontend Developer

### 🤖 AI/NLP-Based Job Matching

The project uses:

- TF-IDF Vectorization
- Cosine Similarity
- Skill-based matching

to compare resume content with job-role requirements.

### 📌 Skill Gap Analysis

The application identifies:

- Skills already present in the resume
- Required skills
- Missing skills

for the recommended career roles.

### 📚 Personalized Learning Roadmap

Based on missing skills, the system generates a personalized learning roadmap containing:

- Skill name
- Importance of the skill
- Topics to learn
- Priority
- Estimated learning time

### 💡 Resume Improvement Suggestions

The application provides suggestions based on detected resume weaknesses and missing sections.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data processing |
| NumPy | Numerical computing |
| Scikit-learn | TF-IDF and Cosine Similarity |
| pdfplumber | PDF text extraction |
| python-docx | DOCX text extraction |
| Regular Expressions | Skill extraction |
| Matplotlib | Data visualization |
| Git | Version control |
| GitHub | Source code hosting |

---

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── job_roles.csv
│
├── screenshots/
│
└── src/
    ├── resume_parser.py
    ├── skill_extractor.py
    ├── resume_scorer.py
    ├── job_recommender.py
    └── learning_roadmap.py
    ---

## ⚙️ How It Works

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
Technical Skill Extraction
      ↓
Resume Quality Scoring
      ↓
Job Profile Matching
      ↓
Career Recommendations
      ↓
Skill Gap Analysis
      ↓
Personalized Learning Roadmap
      ↓
Resume Improvement Suggestions
## 📊 Job Role Dataset

The project contains a predefined dataset of technical job roles and their required skills.

File:

```text
data/job_roles.csv
The dataset is used to calculate skill matching and recommend suitable career roles.

---

## 🚀 How to Run Locally

### 1. Clone the Repository

git clone https://github.com/vs9829990151-dotcom/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer

### 2. Create Virtual Environment

python -m venv venv

### 3. Activate Virtual Environment

For Windows:

venv\Scripts\activate

### 4. Install Dependencies

pip install -r requirements.txt

### 5. Run the Application

streamlit run app.py

The application will open in your browser.

---

## 📸 Application Screenshots

Screenshots of the application can be added in the `screenshots/` directory.

Recommended screenshots:

1. Resume Upload
2. Resume Score
3. Detected Skills
4. Job Recommendations
5. Skill Gap Analysis
6. Personalized Learning Roadmap

---

## 🎯 Use Cases

- Students can analyze their resumes before placement applications.
- Job seekers can identify missing technical skills.
- Candidates can discover suitable career roles.
- Users can understand their resume strengths and weaknesses.
- Students can create a personalized learning plan.
- Candidates can improve their resumes before applying for jobs.

---
## 🔮 Future Enhancements

Future versions of the project can include:

- Advanced NLP-based resume understanding
- Transformer-based skill extraction
- Deep Learning-based resume analysis
- Real-time job API integration
- LinkedIn job recommendations
- Resume keyword optimization
- Multiple resume comparison
- Job description matching
- Resume improvement using Generative AI
- Cloud-based database
- User authentication
- Resume builder functionality

---

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

**Live Application:**  
https://ai-resume-analyzer-e5qw96dus45khnxxyjdq5o.streamlit.app/

**Source Code:**  
https://github.com/vs9829990151-dotcom/AI-Resume-Analyzer

---

## 👨‍💻 Author

**Vishal Singh**

BCA Artificial Intelligence & Machine Learning Student  
Poornima University

This project was developed as a portfolio project to demonstrate practical skills in:

- Python
- Machine Learning
- NLP
- Data Analysis
- Streamlit
- Git & GitHub

---

## ⭐ Project Highlights

**AI Resume Analyzer → Skill Extraction → Resume Scoring → Job Recommendation → Skill Gap Analysis → Personalized Learning Roadmap**