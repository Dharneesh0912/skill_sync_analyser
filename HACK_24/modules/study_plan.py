import json
import os

def load_study_plans():
    """
    Load study plans from JSON file
    """
    data_path = os.path.join('data', 'study_plans.json')
    try:
        with open(data_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {data_path} not found. Using default study plans.")
        return get_default_study_plans()
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {data_path}. Using default study plans.")
        return get_default_study_plans()

def get_default_study_plans():
    """
    Return default study plans if JSON file is not available
    """
    return {
        "Python": "1. Start with Python basics on Codecademy or Coursera\n2. Practice on HackerRank Python challenges\n3. Build a small project like a calculator or todo app\n4. Learn popular libraries like Pandas, NumPy, and Flask",
        "Java": "1. Learn Java syntax and OOP concepts on Udemy\n2. Practice on LeetCode with Java problems\n3. Build a console application\n4. Learn Spring Boot for backend development",
        "JavaScript": "1. Complete JavaScript basics on freeCodeCamp\n2. Learn DOM manipulation and events\n3. Practice with small interactive web projects\n4. Learn React or Vue.js framework",
        "C++": "1. Learn C++ syntax and memory management\n2. Practice data structures and algorithms in C++\n3. Work on competitive programming problems\n4. Build a performance-intensive application",
        "SQL": "1. Learn basic SQL queries on W3Schools\n2. Practice on SQLZoo or LeetCode database problems\n3. Learn about database design and normalization\n4. Work with real datasets and complex queries",
        "AWS": "1. Start with AWS Cloud Practitioner essentials\n2. Hands-on with EC2, S3, and RDS services\n3. Learn about IAM and security best practices\n4. Prepare for AWS Solutions Architect certification",
        "React": "1. Learn React fundamentals on official documentation\n2. Build components and manage state\n3. Learn React Router for navigation\n4. Create a full CRUD application with React",
        "Machine Learning": "1. Learn Python for data science\n2. Study linear algebra and statistics basics\n3. Take Andrew Ng's ML course on Coursera\n4. Build projects with scikit-learn and TensorFlow",
        "Data Structures": "1. Study arrays, linked lists, stacks, and queues\n2. Learn trees and graphs concepts\n3. Practice implementation in your preferred language\n4. Solve problems on LeetCode and HackerRank",
        "Algorithms": "1. Learn time and space complexity analysis\n2. Study sorting and searching algorithms\n3. Practice dynamic programming problems\n4. Master graph algorithms and problem-solving patterns",
        "Docker": "1. Learn Docker basics and container concepts\n2. Practice building and running containers\n3. Learn Docker Compose for multi-container apps\n4. Study Docker networking and volumes",
        "Kubernetes": "1. Learn Kubernetes architecture and components\n2. Practice with minikube or kind clusters\n3. Learn deployments, services, and ingress\n4. Study Helm charts and Kubernetes security",
        "Distributed Systems": "1. Study system design principles\n2. Learn about microservices architecture\n3. Practice with message queues and distributed caching\n4. Build a simple distributed application",
        "Data Visualization": "1. Learn matplotlib and seaborn for basic plots\n2. Study Tableau or Power BI for business intelligence\n3. Practice creating dashboards and interactive visualizations\n4. Learn best practices for data storytelling"
    }

def generate_study_plan(missing_skills):
    """
    Generate study plan for missing skills
    """
    study_plans = load_study_plans()
    result = {}
    
    for skill in missing_skills:
        # Try to find exact match first
        if skill in study_plans:
            result[skill] = study_plans[skill]
        else:
            # Try to find similar skill
            found = False
            for available_skill, plan in study_plans.items():
                if skill.lower() in available_skill.lower() or available_skill.lower() in skill.lower():
                    result[skill] = plan
                    found = True
                    break
            
            # If no specific plan found, use a generic one
            if not found:
                result[skill] = f"Study {skill} through online courses, practice projects, and documentation. Focus on practical applications and build a portfolio project demonstrating your {skill} skills."
    
    return result

# Compatibility function - same as generate_study_plan
def generate_study_plans(missing_skills):
    """
    Compatibility function - same as generate_study_plan
    """
    return generate_study_plan(missing_skills)

def get_study_plan_for_skill(skill):
    """
    Get study plan for a specific skill
    """
    study_plans = load_study_plans()
    return study_plans.get(skill, f"No specific study plan found for {skill}. Recommended: Online courses and practical projects.")

# Test function
def test_study_plan():
    # Test with missing skills
    missing_skills = ["Python", "React", "AWS", "NonExistentSkill"]
    study_plan = generate_study_plan(missing_skills)
    
    print("Generated Study Plans:")
    for skill, plan in study_plan.items():
        print(f"\n{skill}:")
        print(plan)
    
    # Test single skill
    print("\nSingle skill study plan:")
    python_plan = get_study_plan_for_skill("Python")
    print(f"Python: {python_plan}")

if __name__ == "__main__":
    test_study_plan()