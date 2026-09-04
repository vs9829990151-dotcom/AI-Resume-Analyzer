# 📄 AI Resume Analyzer & Job Recommendation System

An AI-powered resume analysis system that analyzes resumes, extracts technical skills, evaluates resume quality, recommends suitable career roles, identifies skill gaps, and generates a personalized learning roadmap.

---

## 🚀 Project Overview

The AI Resume Analyzer & Job Recommendation System helps students and job seekers understand how well their resume matches different technical career roles.

The system accepts resumes in PDF and DOCX formats and automatically performs:

- Resume text extraction
- Technical skill detection
- Resume quality scoring
- Resume section analysis
- AI/NLP-based job matching
- Skill gap analysis
- Career recommendations
- Personalized learning roadmap
- Resume improvement suggestions

The project is built using Python, Streamlit, Pandas, NumPy and Scikit-learn.

---

## ✨ Key Features

### 📄 Resume Upload

Upload your resume in:

- PDF
- DOCX

### 🧠 Skill Extraction

Automatically detects technical skills such as:

- Python
- C++
- Java
- SQL
- Pandas
- NumPy
- Machine Learning
- Deep Learning
- NLP
- Power BI
- Excel
- TensorFlow
- PyTorch
- Git
- Streamlit
- Flask
- Django
- And many more

### 📊 Resume Quality Score

The system calculates a score out of 100 based on:

- Technical Skills
- Resume Sections
- Content
- Contact Information

### 📋 Resume Section Analysis

Checks whether important sections are present:

- Profile / Summary
- Education
- Experience
- Projects
- Skills

### 💡 Resume Improvement Suggestions

The system provides suggestions to improve the resume based on detected weaknesses.

### 🎯 Job Role Recommendation

The system compares the resume with predefined job profiles and recommends suitable roles.

Example roles:

- Data Scientist
- Data Analyst
- Machine Learning Engineer
- Python Developer
- Data Engineer
- NLP Engineer
- Business Analyst
- Frontend Developer

### 🤖 AI/NLP Similarity

Uses TF-IDF Vectorization and Cosine Similarity to compare resume content with job-role profiles.

### 📚 Skill Gap Analysis

Identifies skills required for the recommended job role that are missing from the resume.

### 🚀 Personalized Learning Roadmap

Generates a learning roadmap based on missing skills.

For each skill, the system provides:

- Why the skill is important
- Topics to learn
- Priority
- Estimated learning time

### 📈 Career Match Analytics

Displays the top recommended job roles with their matching scores.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data processing |
| NumPy | Numerical computing |
| Scikit-learn | TF-IDF and cosine similarity |
| pdfplumber | PDF text extraction |
| python-docx | DOCX text extraction |
| Matplotlib | Data visualization |
| Git | Version control |
| GitHub | Project hosting |

---

## 🏗️ Project Structure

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

The system follows a simple AI-powered resume analysis workflow:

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
### 🔍 Analysis Process

1. **Resume Upload**  
   Upload your resume in PDF or DOCX format.

2. **Text Extraction**  
   The system extracts text from the uploaded resume.

3. **Skill Extraction**  
   Technical skills are automatically detected.

4. **Resume Scoring**  
   The resume is scored based on skills, sections, content and contact information.

5. **Job Matching**  
   The system matches the resume with suitable job roles using TF-IDF and Cosine Similarity.

6. **Skill Gap Analysis**  
   Missing skills required for the recommended job role are identified.

7. **Learning Roadmap**  
   A personalized learning roadmap is generated for missing skills.

8. **Improvement Suggestions**  
   The system provides suggestions to improve the resume.
   ---

## ✨ Key Features

- 📄 **PDF & DOCX Resume Upload**
- 🔍 **Automatic Resume Text Extraction**
- 🧠 **AI-Based Skill Detection**
- 📊 **Resume Quality Score**
- 🎯 **ATS-Style Resume Analysis**
- 💼 **Job Role Recommendations**
- 📌 **Skill Match Percentage**
- ❌ **Missing Skill Detection**
- 📚 **Personalized Learning Roadmap**
- 💡 **Resume Improvement Suggestions**
- 📈 **Career Match Analytics**
- 🎨 **Professional Streamlit Dashboard**
- ⚡ **Fast Resume Analysis**
---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF and Cosine Similarity |
| pdfplumber | PDF text extraction |
| python-docx | DOCX text extraction |
| Regular Expressions | Skill detection |
| Git & GitHub | Version control and project hosting |
---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
### 2. Create Virtual Environment

```bash
python -m venv venv
### 3. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
### 4. Install Dependencies

```bash
pip install -r requirements.txt
### 5. Run the Application

```bash
streamlit run app.py
---

## 📊 Project Workflow
```text
Resume Upload
      ↓
Text Extraction
      ↓
Skill Detection
      ↓
Resume Scoring
      ↓
Job Role Matching
      ↓
Skill Gap Analysis
      ↓
Learning Roadmap
      ↓
Improvement Suggestions
---

## 📸 Application Screenshots
### 🎯 Use Cases

- Students can analyze their resumes before applying for placements.
- Job seekers can identify missing skills for their target roles.
- Candidates can discover suitable career opportunities.
- Users can create a personalized learning plan based on their skill gaps.
---

## 🔮 Future Enhancements

- 🤖 Advanced NLP-based resume understanding
- 🧠 Deep Learning-based skill extraction
- 🌐 Real-time job listing integration
- 🎯 More accurate ATS score prediction
- 📈 Job market trend analysis
- 👤 User login and resume history
- ☁️ Cloud deployment
---

## 👨‍💻 Author

Developed as a portfolio project to demonstrate skills in Python, Machine Learning, NLP, Data Analysis and Streamlit.

---