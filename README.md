# 🎯 ResumeMatch AI

**Resume Match Analyzer: A Tool for Measuring Resume Compatibility with Job Descriptions**

ResumeMatch AI is a Python-based application that analyses resumes against job descriptions, calculates an estimated compatibility score, identifies matching and missing keywords, and provides recommendations to improve resume alignment.

## 🚀 Features

- **Resume Upload:** Supports PDF, DOCX and TXT formats.
- **Match Percentage:** Calculates estimated compatibility between a resume and a job description.
- **Keyword Analysis:** Extracts important keywords from job descriptions.
- **Matched Keywords:** Identifies relevant keywords present in the resume.
- **Missing Keywords:** Highlights potentially missing skills and keywords.
- **Smart Recommendations:** Provides suggestions to improve resume alignment.
- **Interactive Dashboard:** Displays results using visual charts and metrics.
- **Downloadable Reports:** Download analysis results as a TXT file.
- **Local Processing:** No external AI API or paid subscription required.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Scikit-learn | TF-IDF and cosine similarity |
| NLP | Text processing and keyword extraction |
| PyPDF | PDF text extraction |
| Python-docx | DOCX text extraction |
| Plotly | Interactive visualisations |

## 📂 Project Structure

```text
resume-match-analyzer/
│
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Git
- A web browser

### 1. Clone the repository

```bash
git clone https://github.com/Abhi-7ck/resume-match-analyzer.git
```

### 2. Navigate to the project directory

```bash
cd resume-match-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🧠 How It Works

ResumeMatch AI uses text similarity and keyword analysis to compare resumes with job descriptions.

### Analysis Process

1. Extract text from the uploaded resume.
2. Clean and preprocess the extracted text.
3. Convert text into numerical representations using TF-IDF.
4. Calculate similarity using cosine similarity.
5. Extract important job description keywords.
6. Identify matched and missing keywords.
7. Calculate the final compatibility score.
8. Generate recommendations.

### Match Score Calculation

The application uses a weighted scoring approach:

```text
Final Match Score =

(70% × Text Similarity)

+

(30% × Keyword Coverage)
```

The score is an automated estimate and does not represent a validated ATS score or guarantee of recruitment success.

## 🔒 Privacy

Resume documents are processed locally by the application.

No external AI API is required.

## 🔮 Future Improvements

- Semantic similarity using Sentence Transformers.
- Advanced technical and soft skill recognition.
- Work experience comparison.
- Education qualification matching.
- Improved ATS compatibility analysis.
- Multilingual resume analysis.
- PDF analysis report generation.
- Multiple resume comparison.

## 📜 License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Abhiranj Chandram Kandiyil**

GitHub: [@Abhi-7ck](https://github.com/Abhi-7ck)

---

⭐ If you find this project useful, consider giving it a star!
