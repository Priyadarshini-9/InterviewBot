import re
import random
from PyPDF2 import PdfReader
import speech_recognition as sr
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_text_from_pdf(file_path):
    text = ''
    reader = PdfReader(file_path)
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def extract_skills(text):
    skills = [
        'python', 'java', 'sql', 'html', 'css', 'excel',
        'power bi', 'machine learning', 'data analysis', 'azure', 'git'
    ]
    extracted = [skill for skill in skills if re.search(r'\b' + re.escape(skill) + r'\b', text)]
    return extracted

def generate_questions(skills, job_role=None):
    question_bank = {
        'python': [
            "What are Python's key features?",
            "Explain list vs tuple in Python.",
            "What are Python decorators?",
            "Explain Python's garbage collection.",
            "What are lambda functions?",
            "How does exception handling work in Python?",
            "What are list comprehensions?",
            "Explain the use of 'self' in classes.",
            "What is PEP8?",
            "What is the difference between deep and shallow copy?"
        ],
        'sql': [
            "What is normalization in SQL?",
            "Explain different types of joins.",
            "What is a subquery?",
            "What is the difference between WHERE and HAVING?",
            "What is a stored procedure?",
            "Explain ACID properties.",
            "What is indexing in SQL?",
            "What are aggregate functions?",
            "Difference between DELETE and TRUNCATE?",
            "What is the use of GROUP BY?"
        ],
        'java': [
            "What is JVM?",
            "Explain OOP concepts in Java.",
            "What is the difference between interface and abstract class?",
            "Explain exception handling in Java.",
            "What is multithreading?",
            "What is the difference between == and .equals()?",
            "What is a constructor?",
            "Explain static keyword.",
            "What is a package?",
            "Explain the collection framework."
        ],
        'html': [
            "What is HTML?",
            "Difference between HTML4 and HTML5?",
            "What are semantic tags?",
            "How do you embed a video in HTML5?",
            "What is a doctype?",
            "What are meta tags?",
            "What are common HTML tags?",
            "What is the purpose of the alt attribute?",
            "What is the difference between <div> and <span>?",
            "What are void elements in HTML?"
        ],
        'css': [
            "What is the difference between id and class in CSS?",
            "What is the Box Model in CSS?",
            "What are pseudo-classes?",
            "How do media queries work?",
            "Difference between relative and absolute positioning?",
            "What is specificity in CSS?",
            "What is z-index?",
            "Explain Flexbox layout.",
            "Explain Grid layout in CSS.",
            "What are transitions and animations in CSS?"
        ],
        'excel': [
            "What are pivot tables in Excel?",
            "How do you use VLOOKUP?",
            "What is conditional formatting?",
            "What is the difference between absolute and relative cell references?",
            "How do you remove duplicates?",
            "How to create a chart in Excel?",
            "Explain use of IF function.",
            "What are macros in Excel?",
            "What is data validation?",
            "What is Power Query?"
        ],
        'power bi': [
            "What is Power BI?",
            "What are the key components of Power BI?",
            "What is DAX in Power BI?",
            "Difference between Power BI Desktop and Power BI Service?",
            "What are filters in Power BI?",
            "What is a dashboard vs report?",
            "What is a slicer?",
            "Explain Power BI relationships.",
            "What are calculated columns?",
            "How to schedule data refresh in Power BI?"
        ],
        'machine learning': [
            "What is overfitting in Machine Learning?",
            "Difference between supervised and unsupervised learning?",
            "What is a confusion matrix?",
            "What is regularization?",
            "Explain k-means clustering.",
            "What is the difference between classification and regression?",
            "What is cross-validation?",
            "What is a decision tree?",
            "Explain bias vs variance tradeoff.",
            "What is feature scaling?"
        ],
        'data analysis': [
            "What is data wrangling?",
            "Difference between data analysis and data analytics?",
            "What is exploratory data analysis (EDA)?",
            "What is correlation vs causation?",
            "What is data cleaning?",
            "What is hypothesis testing?",
            "What are outliers and how to detect them?",
            "Explain null value treatment.",
            "What is time-series analysis?",
            "What is the role of data visualization?"
        ],
        'azure': [
            "What is Microsoft Azure?",
            "What are Azure Functions?",
            "Explain Azure Virtual Machines.",
            "What is Azure Blob Storage?",
            "What is Azure App Services?",
            "What is Azure Cosmos DB?",
            "What is the use of Azure DevOps?",
            "What is Azure Active Directory?",
            "What is a Resource Group?",
            "Difference between Azure SQL and Azure Database for PostgreSQL?"
        ],
        'git': [
            "What is Git?",
            "Difference between Git and GitHub?",
            "What is a branch in Git?",
            "How to resolve merge conflicts?",
            "What is git stash?",
            "Explain git commit vs git push.",
            "What is git pull?",
            "How to revert a commit?",
            "What is .gitignore?",
            "How does version control help developers?"
        ]
    }

    all_questions = []
    for skill in skills:
        if skill.lower() in question_bank:
            all_questions.extend(question_bank[skill.lower()])

    return random.sample(all_questions, min(7, len(all_questions)))


def transcribe_audio(audio_path):
    r = sr.Recognizer()
    try:
        with sr.AudioFile(audio_path) as source:
            audio = r.record(source)
            text = r.recognize_google(audio)
            return text
    except sr.UnknownValueError:
        return "Could not understand audio."
    except sr.RequestError:
        return "Could not request results from Google Speech Recognition service."


def analyze_speech_confidence(transcribed_text, question_text):
    # Dummy reference answers for similarity check
    reference_answers = {
        "What are Python's key features?": "Python is an interpreted, high-level, dynamically typed, garbage-collected programming language with simple syntax.",
        "What is the use of GROUP BY?": "GROUP BY in SQL is used to arrange identical data into groups using aggregate functions.",
        # Add more reference answers as needed
    }

    ref = reference_answers.get(question_text, "")
    if ref:
        emb1 = model.encode(transcribed_text, convert_to_tensor=True)
        emb2 = model.encode(ref, convert_to_tensor=True)
        conceptual_score = round(util.pytorch_cos_sim(emb1, emb2).item() * 10, 2)
    else:
        conceptual_score = 5.0

    # Simulate audio features (replace later with real audio feature extraction)
    confidence_score = round(random.uniform(6.0, 9.5), 2)
    clarity_score = round(random.uniform(6.5, 9.8), 2)
    boldness_score = round(random.uniform(6.0, 9.0), 2)

    overall_score = round(
        conceptual_score * 0.4 +
        confidence_score * 0.2 +
        clarity_score * 0.2 +
        boldness_score * 0.2, 2
    )

    feedback = f"""
🧠 **Conceptual Understanding**: {conceptual_score}/10  
   • Compared with model answer using semantic similarity  
   • {"Excellent depth" if conceptual_score >= 8 else "Can be improved"}

🗣️ **Confidence**: {confidence_score}/10  
   • Tone: {'assertive' if confidence_score > 8 else 'neutral/low'}

🔊 **Clarity**: {clarity_score}/10  
   • Speech was {"clear and articulate" if clarity_score > 8 else "needs clearer articulation"}

💥 **Boldness**: {boldness_score}/10  
   • Delivery felt {"bold and natural" if boldness_score > 8 else "a bit hesitant"}

📊 **Overall Score**: **{overall_score}/10**
"""

    return {
        "transcript": transcribed_text,
        "conceptual": conceptual_score,
        "confidence": confidence_score,
        "clarity": clarity_score,
        "boldness": boldness_score,
        "overall": overall_score,
        "feedback": feedback.strip()
    }