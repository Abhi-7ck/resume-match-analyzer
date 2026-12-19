import re
from collections import Counter

from pypdf import PdfReader
from docx import Document

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# STOPWORDS

STOPWORDS = {
    "the", "and", "for", "with", "you", "your",
    "our", "are", "this", "that", "will", "have",
    "has", "had", "from", "into", "about", "who",
    "what", "when", "where", "which", "their",
    "they", "them", "than", "then", "also", "can",
    "could", "should", "would", "must", "may",
    "job", "role", "work", "working", "team",
    "company", "experience", "years", "year",
    "using", "use", "used", "required", "preferred",
    "responsibilities", "requirements", "including",
    "strong", "good", "excellent", "knowledge",
    "ability", "skills", "skill"
}


# TEXT EXTRACTION

def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):

        reader = PdfReader(uploaded_file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    elif file_name.endswith(".docx"):

        document = Document(uploaded_file)

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        for table in document.tables:

            for row in table.rows:

                text += "\n" + " ".join(
                    cell.text for cell in row.cells
                )

        return text

    elif file_name.endswith(".txt"):

        return uploaded_file.getvalue().decode(
            "utf-8-sig",
            errors="replace"
        )

    raise ValueError("Unsupported file format.")


# TEXT CLEANING

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9+#.\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# KEYWORD EXTRACTION

def extract_keywords(text, top_n=25):

    cleaned = clean_text(text)

    words = re.findall(
        r"[a-z][a-z0-9+#.]*",
        cleaned
    )

    words = [
        word for word in words
        if word not in STOPWORDS
        and len(word) > 1
        and not word.isdigit()
    ]

    counts = Counter(words)

    return [
        word for word, count in counts.most_common(top_n)
    ]


# SIMILARITY CALCULATION

def calculate_similarity(resume, job_description):

    word_vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=5000,
        sublinear_tf=True,
        token_pattern=r"(?u)\b\w[\w+#.]*\b"
    )

    word_matrix = word_vectorizer.fit_transform(
        [resume, job_description]
    )

    word_similarity = cosine_similarity(
        word_matrix[0:1],
        word_matrix[1:2]
    )[0][0]


    char_vectorizer = TfidfVectorizer(
        analyzer="char",
        ngram_range=(3, 5),
        max_features=10000,
        sublinear_tf=True
    )

    char_matrix = char_vectorizer.fit_transform(
        [resume, job_description]
    )

    char_similarity = cosine_similarity(
        char_matrix[0:1],
        char_matrix[1:2]
    )[0][0]


    similarity = (
        word_similarity * 0.75
        + char_similarity * 0.25
    )

    return round(similarity * 100, 2)


# MAIN ANALYSIS ENGINE

def analyze_resume(resume_text, job_description):

    resume = clean_text(resume_text)

    job = clean_text(job_description)

    if not resume or not job:

        raise ValueError(
            "Resume and job description cannot be empty."
        )


    # Calculate similarity

    similarity_score = calculate_similarity(
        resume,
        job
    )


    # Extract keywords

    job_keywords = extract_keywords(
        job_description,
        top_n=25
    )

    resume_keywords = set(
        extract_keywords(
            resume_text,
            top_n=100
        )
    )


    matched_keywords = []

    missing_keywords = []


    for keyword in job_keywords:

        if keyword in resume_keywords:

            matched_keywords.append(keyword)

        else:

            missing_keywords.append(keyword)


    # Keyword coverage

    if job_keywords:

        keyword_coverage = (
            len(matched_keywords)
            / len(job_keywords)
        ) * 100

    else:

        keyword_coverage = 0


    # Final match score

    final_score = (
        similarity_score * 0.70
        + keyword_coverage * 0.30
    )

    final_score = round(
        min(100, max(0, final_score)),
        2
    )


    # Recommendations

    recommendations = []

    if final_score < 40:

        recommendations.append(
            "Your resume has relatively low text similarity "
            "with this job description. Review the required "
            "skills and experience."
        )

    elif final_score < 70:

        recommendations.append(
            "Your resume has a moderate match. Consider "
            "improving the alignment between your experience "
            "and the job requirements."
        )

    else:

        recommendations.append(
            "Your resume has a relatively strong text match "
            "with this job description."
        )


    if missing_keywords:

        recommendations.append(
            "Review missing keywords and add relevant skills "
            "or experience where you genuinely have them."
        )


    if len(matched_keywords) < 5:

        recommendations.append(
            "Include more specific technical skills, tools "
            "and professional competencies relevant to the role."
        )


    recommendations.append(
        "Use measurable achievements and clear descriptions "
        "of your previous responsibilities."
    )


    return {

        "match_score": final_score,

        "similarity_score": similarity_score,

        "keyword_coverage": round(
            keyword_coverage,
            2
        ),

        "matched_keywords": matched_keywords,

        "missing_keywords": missing_keywords,

        "recommendations": recommendations

    }
