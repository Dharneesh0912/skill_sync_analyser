import json
import os
import random

def load_quiz_questions():
    """
    Load quiz questions from JSON file
    """
    data_path = os.path.join('data', 'mcqs.json')
    try:
        with open(data_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {data_path} not found. Using sample questions.")
        return get_sample_questions()
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {data_path}. Using sample questions.")
        return get_sample_questions()

def get_sample_questions():
    """
    Return sample questions if JSON file is not available
    """
    return {
        "Python": [
            {
                "id": 1,
                "question": "What is the output of print(2 ** 3 ** 2) in Python?",
                "options": ["64", "512", "36", "72"],
                "answer": "512"
            },
            {
                "id": 2,
                "question": "Which of these is NOT a built-in data structure in Python?",
                "options": ["List", "Tuple", "Array", "Dictionary"],
                "answer": "Array"
            }
        ],
        "JavaScript": [
            {
                "id": 1,
                "question": "What does '===' operator do in JavaScript?",
                "options": ["Type conversion and value comparison", "Only value comparison", "Only type comparison", "Strict equality comparison"],
                "answer": "Strict equality comparison"
            }
        ],
        "SQL": [
            {
                "id": 1,
                "question": "Which SQL clause is used to filter records?",
                "options": ["FILTER", "WHERE", "HAVING", "CONDITION"],
                "answer": "WHERE"
            }
        ]
    }

def get_quiz_questions(role, num_questions=5):
    """
    Get random quiz questions based on role requirements
    """
    all_questions = load_quiz_questions()
    
    # Map roles to relevant skills
    role_to_skills = {
        "Software Engineer": ["Python", "Java", "C++", "Algorithms", "Data Structures"],
        "Data Scientist": ["Python", "R", "SQL", "Machine Learning", "Statistics"],
        "Frontend Developer": ["JavaScript", "HTML", "CSS", "React", "TypeScript"],
        "Cloud Engineer": ["AWS", "Python", "Networking", "Security", "Docker"],
        "Data Analyst": ["SQL", "Python", "Excel", "Tableau", "Data Visualization"],
        "DevOps Engineer": ["Azure", "Docker", "Kubernetes", "CI/CD", "PowerShell"],
        "Backend Engineer": ["Java", "Spring Boot", "Microservices", "AWS", "Database Design"],
        "iOS Developer": ["Swift", "Objective-C", "iOS SDK", "Xcode", "UI/UX Design"],
        "Data Engineer": ["Python", "SQL", "Spark", "Big Data", "ETL"],
        "Embedded Systems Engineer": ["C", "C++", "Python", "RTOS", "Embedded Linux"],
        "Autopilot Engineer": ["Python", "C++", "Machine Learning", "Computer Vision", "Robotics"],
        "Full Stack Developer": ["JavaScript", "React", "Node.js", "Python", "SQL"],
        "Product Manager": ["Product Strategy", "Market Research", "Agile", "SQL", "Data Analysis"]
    }
    
    # Get relevant skills for the role
    relevant_skills = role_to_skills.get(role, ["Python", "JavaScript", "SQL"])
    
    # Collect questions from relevant skill categories
    selected_questions = []
    for skill in relevant_skills:
        if skill in all_questions:
            selected_questions.extend(all_questions[skill])
    
    # If no questions found for specific skills, use all available questions
    if not selected_questions:
        for skill_questions in all_questions.values():
            selected_questions.extend(skill_questions)
    
    # Select random questions
    if len(selected_questions) > num_questions:
        selected_questions = random.sample(selected_questions, num_questions)
    else:
        # If we don't have enough questions, duplicate some (for testing)
        while len(selected_questions) < num_questions and selected_questions:
            selected_questions.append(random.choice(selected_questions))
    
    return selected_questions

def calculate_quiz_score(questions, user_answers):
    """
    Calculate quiz score based on user answers
    """
    score = 0
    for question in questions:
        question_id = question["id"]
        correct_answer = question["answer"]
        user_answer = user_answers.get(question_id, "No answer")
        
        if user_answer == correct_answer:
            score += 1
    
    return score

# Compatibility function - same as get_quiz_questions
def get_company_role_questions(company, role, num_questions=5):
    """
    Compatibility function - same as get_quiz_questions
    """
    return get_quiz_questions(role, num_questions)

def get_quiz_feedback(score, total_questions):
    """
    Get feedback based on quiz performance
    """
    percentage = (score / total_questions) * 100
    
    if percentage >= 80:
        return "Excellent! You have strong knowledge in this area."
    elif percentage >= 60:
        return "Good job! You have decent knowledge but could use some practice."
    else:
        return "Keep learning! Review the study materials and try again."

# Test function
def test_quiz_engine():
    # Test getting questions for a role
    questions = get_quiz_questions("Software Engineer", 3)
    print("Quiz Questions for Software Engineer:")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q['question']}")
        print(f"   Options: {q['options']}")
        print(f"   Answer: {q['answer']}")
        print()
    
    # Test score calculation
    user_answers = {
        1: "512",
        2: "Array"
    }
    score = calculate_quiz_score(questions, user_answers)
    print(f"Score: {score}/{len(questions)}")
    
    # Test feedback
    feedback = get_quiz_feedback(score, len(questions))
    print(f"Feedback: {feedback}")

if __name__ == "__main__":
    test_quiz_engine()