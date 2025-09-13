from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import os
from werkzeug.utils import secure_filename
import json

# Import your custom modules
from modules.parser import extract_text_from_file, extract_skills
from modules.skill_matcher import match_skills, get_companies_data, get_roles_for_company, get_required_skills
from modules.study_plan import generate_study_plan
from modules.quiz_engine import get_quiz_questions, calculate_quiz_score

app = Flask(__name__)
app.secret_key = 'resume_matcher_secret_key_2024'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Add enumerate to Jinja2 globals
app.jinja_env.globals.update(enumerate=enumerate)

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('data', exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    companies_data = get_companies_data()
    return render_template('index.html', companies=companies_data)

@app.route('/get_roles/<company>')
def get_roles(company):
    roles = get_roles_for_company(company)
    return jsonify(roles)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'resume' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
    
    file = request.files['resume']
    company = request.form.get('company')
    role = request.form.get('role')
    
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if not (company and role):
        flash('Please select both a company and a role')
        return redirect(url_for('index'))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Extract text from resume
            text = extract_text_from_file(filepath)
            
            # Extract skills from text
            extracted_skills = extract_skills(text)
            
            # Match skills with job requirements
            match_result = match_skills(extracted_skills, company, role)
            
            # Store results in session
            session['extracted_skills'] = extracted_skills
            session['company'] = company
            session['role'] = role
            session['match_result'] = match_result
            
            # Generate study plan if there are missing skills
            if match_result['missing_skills']:
                study_plan = generate_study_plan(match_result['missing_skills'])
                session['study_plan'] = study_plan
            else:
                session['study_plan'] = {}
            
            return redirect(url_for('results'))
            
        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            return redirect(url_for('index'))
    
    flash('Invalid file type. Please upload a PDF or DOCX file.')
    return redirect(url_for('index'))

@app.route('/results')
def results():
    extracted_skills = session.get('extracted_skills', [])
    company = session.get('company', '')
    role = session.get('role', '')
    match_result = session.get('match_result', [])
    study_plan = session.get('study_plan', {})
    
    return render_template('results.html',
                         extracted_skills=extracted_skills,
                         company=company,
                         role=role,
                         match_score=match_result.get('match_score', 0),
                         matched_skills=match_result.get('matched_skills', []),
                         missing_skills=match_result.get('missing_skills', []),
                         required_skills=match_result.get('required_skills', []),
                         all_skills=match_result.get('all_skills', []),
                         study_plan=study_plan)

@app.route('/quiz')
def quiz():
    company = session.get('company', '')
    role = session.get('role', '')
    
    if not company or not role:
        flash('Please analyze a resume first to take the quiz')
        return redirect(url_for('index'))
    
    questions = get_quiz_questions(role)
    session['quiz_questions'] = questions
    session['quiz_company'] = company
    session['quiz_role'] = role
    
    return render_template('quiz.html', 
                         questions=questions, 
                         company=company, 
                         role=role)

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    questions = session.get('quiz_questions', [])
    user_answers = {}
    
    for question in questions:
        answer_key = f"question_{question['id']}"
        user_answers[question['id']] = request.form.get(answer_key, 'No answer')
    
    score = calculate_quiz_score(questions, user_answers)
    
    # Calculate quiz percentage
    quiz_percentage = (score / len(questions)) * 100 if questions else 0
    
    session['quiz_score'] = score
    session['quiz_percentage'] = quiz_percentage
    session['quiz_answers'] = user_answers
    
    return redirect(url_for('quiz_results'))

@app.route('/quiz_results')
def quiz_results():
    score = session.get('quiz_score', 0)
    quiz_percentage = session.get('quiz_percentage', 0)
    user_answers = session.get('quiz_answers', {})
    questions = session.get('quiz_questions', [])
    company = session.get('quiz_company', '')
    role = session.get('quiz_role', '')
    
    return render_template('score.html', 
                         score=score,
                         quiz_percentage=quiz_percentage,
                         total_questions=len(questions),
                         questions=questions, 
                         user_answers=user_answers,
                         company=company,
                         role=role)

@app.route('/restart')
def restart():
    """Clear session and restart the application"""
    session.clear()
    flash('Session cleared. You can start a new analysis.')
    return redirect(url_for('index'))

@app.errorhandler(413)
def too_large(e):
    flash('File too large. Please upload a file smaller than 16MB.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    print("Starting Resume Matcher Application...")
    print("Available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    app.run(debug=True, use_reloader=False)