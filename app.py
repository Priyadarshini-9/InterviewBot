# import os
# from flask import Flask, render_template, request, redirect, url_for
# from werkzeug.utils import secure_filename
# from resume_parser import extract_text_from_pdf, extract_skills, generate_questions, transcribe_audio, analyze_speech_confidence

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['AUDIO_UPLOAD_FOLDER'] = 'audio_uploads'

# # Ensure directories exist
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['AUDIO_UPLOAD_FOLDER'], exist_ok=True)


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     resume = request.files['resume']
#     job_role = request.form['job_role']
#     filename = secure_filename(resume.filename)
#     resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#     resume.save(resume_path)

#     resume_text = extract_text_from_pdf(resume_path)
#     skills = extract_skills(resume_text)
#     questions = generate_questions(skills)

#     return render_template('questions.html', skills=skills, job_role=job_role, questions=questions)


# @app.route('/submit_answers', methods=['POST'])
# def submit_answers():
#     answers = []
#     feedback = []
#     for i in range(1, 21):  # assuming max 20 questions
#         text_answer = request.form.get(f'answer{i}')
#         voice_file = request.files.get(f'voice_answer{i}')

#         final_answer = ""
#         feedback_text = ""

#         if voice_file and voice_file.filename != '':
#             voice_filename = secure_filename(voice_file.filename)
#             voice_path = os.path.join(app.config['AUDIO_UPLOAD_FOLDER'], voice_filename)
#             voice_file.save(voice_path)

#             # Transcribe the voice and analyze
#             transcribed_text = transcribe_audio(voice_path)
#             confidence_score, clarity, boldness = analyze_speech_confidence(transcribed_text)

#             final_answer = transcribed_text
#             feedback_text = f"Confidence Score: {confidence_score}%, Clarity: {clarity}, Boldness: {boldness}"
#         elif text_answer:
#             final_answer = text_answer
#             feedback_text = "Answer submitted as text. No voice feedback."

#         if final_answer:
#             answers.append(f"Q{i}: {final_answer}")
#             feedback.append(feedback_text)

#     return render_template('thankyou.html', answers=answers, feedback=feedback)


# if __name__ == '__main__':
#     app.run(debug=True)


# import os
# from flask import Flask, render_template, request, redirect, url_for
# from werkzeug.utils import secure_filename
# from resume_parser import extract_text_from_pdf, extract_skills, generate_questions, transcribe_audio, analyze_speech_confidence

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['AUDIO_UPLOAD_FOLDER'] = 'audio_uploads'

# # Ensure upload folders exist
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['AUDIO_UPLOAD_FOLDER'], exist_ok=True)

# ------------------ ROUTES ------------------

# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     if 'resume' not in request.files:
#         return "No resume file part", 400

#     resume = request.files['resume']
#     job_role = request.form.get('job_role', '').strip()

#     if resume.filename == '' or job_role == '':
#         return "Missing resume or job role", 400

#     filename = secure_filename(resume.filename)
#     resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#     resume.save(resume_path)

#     resume_text = extract_text_from_pdf(resume_path)
#     skills = extract_skills(resume_text)
#     questions = generate_questions(skills, job_role=job_role)  # Optional enhancement

#     return render_template('questions.html', skills=skills, job_role=job_role, questions=questions)


# @app.route('/submit_answers', methods=['POST'])
# def submit_answers():
#     answers = []
#     feedback = []

#     for i in range(1, 21):  # You can increase or parameterize this limit
#         text_answer = request.form.get(f'answer{i}')
#         voice_file = request.files.get(f'voice_answer{i}')

#         final_answer = ""
#         feedback_text = ""

#         # Voice input handling
#         if voice_file and voice_file.filename != '':
#             voice_filename = secure_filename(voice_file.filename)
#             voice_path = os.path.join(app.config['AUDIO_UPLOAD_FOLDER'], voice_filename)
#             voice_file.save(voice_path)

#             transcribed_text = transcribe_audio(voice_path)
#             confidence_score, clarity, boldness = analyze_speech_confidence(transcribed_text)

#             final_answer = transcribed_text
#             feedback_text = f"Confidence Score: {confidence_score:.1f}%, Clarity: {clarity}, Boldness: {boldness}"

#         # Text input fallback
#         elif text_answer and text_answer.strip():
#             final_answer = text_answer.strip()
#             feedback_text = "Answer submitted as text. Voice feedback not available."

#         if final_answer:
#             answers.append(f"Q{i}: {final_answer}")
#             feedback.append(feedback_text)

#     return render_template('thankyou.html', answers=answers, feedback=feedback)


# # ------------------ MAIN ------------------

# if __name__ == '__main__':
#     app.run(debug=True)




# finally1 import os
# from flask import Flask, render_template, request,redirect, url_for, session
# from werkzeug.utils import secure_filename
# from resume_parser import extract_text_from_pdf, extract_skills, generate_questions, transcribe_audio, analyze_speech_confidence

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['AUDIO_UPLOAD_FOLDER'] = 'audio_uploads'
# app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

# # Ensure upload folders exist
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['AUDIO_UPLOAD_FOLDER'], exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# # ------------------ ROUTES ------------------

# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     if 'resume' not in request.files:
#         return "No resume file part", 400

#     resume = request.files['resume']
#     job_role = request.form.get('job_role', '').strip()

#     if resume.filename == '' or job_role == '':
#         return "Missing resume or job role", 400

#     if not allowed_file(resume.filename):
#         return "Invalid file type. Please upload a PDF or DOCX file.", 400

#     filename = secure_filename(resume.filename)
#     resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#     resume.save(resume_path)

#     try:
#         resume_text = extract_text_from_pdf(resume_path)
#         skills = extract_skills(resume_text)
#         questions = generate_questions(skills, job_role=job_role)
#     except Exception as e:
#         return f"Error processing resume: {str(e)}", 500

#     return render_template('questions.html', skills=skills, job_role=job_role, questions=questions)


# @app.route('/submit_answers', methods=['POST'])
# def submit_answers():
#     question_count = 20  # Make dynamic if needed
#     responses = {}

#     for i in range(1, question_count + 1):
#         question = request.form.get(f'question{i}')  # Grab the actual question text
#         answer_text = request.form.get(f'answer{i}')
#         voice_file = request.files.get(f'voice_answer{i}')

#         answer_value = ''
#         feedback = ''

#         if voice_file and voice_file.filename != '':
#             voice_filename = secure_filename(voice_file.filename)
#             voice_path = os.path.join(app.config['AUDIO_UPLOAD_FOLDER'], voice_filename)
#             voice_file.save(voice_path)

#             try:
#                 transcribed_text = transcribe_audio(voice_path)
#                 confidence_score, clarity, boldness = analyze_speech_confidence(transcribed_text)

#                 answer_value = transcribed_text
#                 feedback = f"🎤 Confidence Score: {confidence_score:.1f}%, Clarity: {clarity}, Boldness: {boldness}"

#             except Exception as e:
#                 feedback = f"Error analyzing voice input: {str(e)}"

#         elif answer_text and answer_text.strip():
#             answer_value = answer_text.strip()
#             feedback = "📝 Answer submitted as text. Voice feedback not available."

#         if answer_value and question:
#             responses[question] = {
#                 'answer': answer_value,
#                 'feedback': feedback
#             }

#     return render_template('thankyou.html', answers=responses)

# # ------------------ MAIN ------------------

# if __name__ == '__main__':
#     app.run(debug=True)



# finally2 import os
# from flask import Flask, render_template, request, redirect, url_for
# from werkzeug.utils import secure_filename
# from resume_parser import (
#     extract_text_from_pdf, extract_skills, generate_questions,
#     transcribe_audio, analyze_speech_confidence
# )

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['AUDIO_UPLOAD_FOLDER'] = 'audio_uploads'
# app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['AUDIO_UPLOAD_FOLDER'], exist_ok=True)


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# # ---------------- ROUTES ----------------

# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     if 'resume' not in request.files:
#         return "No resume file part", 400

#     resume = request.files['resume']
#     job_role = request.form.get('job_role', '').strip()

#     if resume.filename == '' or job_role == '':
#         return "Missing resume or job role", 400

#     if not allowed_file(resume.filename):
#         return "Invalid file type. Please upload a PDF or DOCX file.", 400

#     filename = secure_filename(resume.filename)
#     resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#     resume.save(resume_path)

#     try:
#         resume_text = extract_text_from_pdf(resume_path)
#         skills = extract_skills(resume_text)
#         questions = generate_questions(skills, job_role=job_role)
#     except Exception as e:
#         return f"Error processing resume: {str(e)}", 500

#     return render_template('questions.html', skills=skills, job_role=job_role, questions=questions)


# @app.route('/submit_answers', methods=['POST'])
# def submit_answers():
#     answers = []
#     total_score = 0
#     count = 0

#     for key in request.form:
#         if key.lower().startswith(("what", "explain", "describe", "difference")):
#             question_text = key
#             answer_text = request.form[key].strip()

#             if not answer_text:
#                 continue

#             result = analyze_speech_confidence(answer_text, question_text)

#             answers.append({
#                 "question": question_text,
#                 "answer": result["transcript"],
#                 "feedback": result["feedback"]
#             })

#             total_score += result["overall"]
#             count += 1

#     if count == 0:
#         return "<h2>❗ No answers were submitted.</h2>"

#     average_score = round(total_score / count, 2)
#     return render_template("report.html", score=average_score, qa=answers)


# # ---------------- MAIN ----------------

# if __name__ == '__main__':
#     app.run(debug=True)


import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from resume_parser import (
    extract_text_from_pdf, extract_skills, generate_questions,
    transcribe_audio, analyze_speech_confidence
)
from utils import evaluator  

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['AUDIO_UPLOAD_FOLDER'] = 'audio_uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['AUDIO_UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# ---------------- ROUTES ----------------

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    if 'resume' not in request.files:
        return "No resume file part", 400

    resume = request.files['resume']
    job_role = request.form.get('job_role', '').strip()

    if resume.filename == '' or job_role == '':
        return "Missing resume or job role", 400

    if not allowed_file(resume.filename):
        return "Invalid file type. Please upload a PDF or DOCX file.", 400

    filename = secure_filename(resume.filename)
    resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    resume.save(resume_path)

    try:
        resume_text = extract_text_from_pdf(resume_path)
        skills = extract_skills(resume_text)
        questions = generate_questions(skills, job_role=job_role)
    except Exception as e:
        return f"Error processing resume: {str(e)}", 500

    return render_template('questions.html', skills=skills, job_role=job_role, questions=questions)


@app.route('/submit_answers', methods=['POST'])
def submit_answers():
    answers = []
    total_score = 0
    count = 0
    scores = []  # For chart.js

    for key in request.form:
        if key.lower().startswith(("what", "explain", "describe", "difference")):
            question_text = key
            answer_text = request.form[key].strip()

            if not answer_text:
                continue

            result = analyze_speech_confidence(answer_text, question_text)

            score = result["overall"]
            scores.append(score)

            answers.append({
                "question": question_text,
                "answer": result["transcript"],
                "feedback": result["feedback"],
                "score": score
            })

            total_score += score
            count += 1

    if count == 0:
        return "<h2>❗ No answers were submitted.</h2>"

    average_score = round(total_score / count, 2)

    return render_template(
        "report.html",
        score=average_score,
        qa=answers,
        score_breakdown=scores  # Pass scores to chart
    )


# ---------------- MAIN ----------------

if __name__ == '__main__':
    app.run(debug=True)
