import json
import os

def load_companies_data():
    """
    Load companies data from JSON file
    """
    data_path = os.path.join('data', 'companies.json')
    try:
        with open(data_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {data_path} not found.")
        return {}
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {data_path}.")
        return {}

def get_companies_data():
    """
    Get list of all companies
    """
    companies_data = load_companies_data()
    return list(companies_data.keys())

def get_roles_for_company(company):
    """
    Get all roles for a specific company
    """
    companies_data = load_companies_data()
    if company in companies_data:
        return list(companies_data[company].keys())
    return []

def get_required_skills(company, role):
    """
    Get required skills for a specific company and role
    """
    companies_data = load_companies_data()
    if company in companies_data and role in companies_data[company]:
        return companies_data[company][role]
    return []

def match_skills(extracted_skills, company, role):
    """
    Match extracted skills with required skills for a role
    """
    # Get required skills for the role
    required_skills = get_required_skills(company, role)
    
    if not required_skills:
        return {
            'match_score': 0,
            'matched_skills': [],
            'missing_skills': [],
            'required_skills': [],
            'all_skills': []
        }
    
    # Convert to lowercase for case-insensitive comparison
    extracted_lower = [skill.lower() for skill in extracted_skills]
    required_lower = [skill.lower() for skill in required_skills]
    
    # Find matched skills (flexible matching)
    matched_skills = []
    for req_skill in required_skills:
        req_lower = req_skill.lower()
        # Check for exact match or partial match
        if any(req_lower == ext_lower or req_lower in ext_lower or ext_lower in req_lower 
               for ext_lower in extracted_lower):
            matched_skills.append(req_skill)
    
    # Find missing skills
    missing_skills = [skill for skill in required_skills if skill not in matched_skills]
    
    # Calculate match score
    match_score = round((len(matched_skills) / len(required_skills)) * 100) if required_skills else 0
    
    # Get all unique skills for chart
    all_skills = list(set(extracted_skills + required_skills))
    
    return {
        'match_score': match_score,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'required_skills': required_skills,
        'all_skills': all_skills
    }

# Additional functions for compatibility
def calculate_match_score(extracted_skills, required_skills):
    """Calculate match score between extracted and required skills"""
    if not required_skills:
        return 0
    
    matched_count = 0
    extracted_lower = [skill.lower() for skill in extracted_skills]
    required_lower = [skill.lower() for skill in required_skills]
    
    for req_skill in required_lower:
        if any(req_skill == ext_skill or req_skill in ext_skill or ext_skill in req_skill 
               for ext_skill in extracted_lower):
            matched_count += 1
    
    return round((matched_count / len(required_skills)) * 100)

def get_missing_skills(extracted_skills, required_skills):
    """Get missing skills from required skills"""
    extracted_lower = [skill.lower() for skill in extracted_skills]
    missing_skills = []
    
    for req_skill in required_skills:
        req_lower = req_skill.lower()
        if not any(req_lower == ext_skill or req_lower in ext_skill or ext_skill in req_lower 
                  for ext_skill in extracted_lower):
            missing_skills.append(req_skill)
    
    return missing_skills

def get_companies_and_roles():
    """Get both companies and their roles (for compatibility)"""
    companies_data = load_companies_data()
    companies = list(companies_data.keys())
    roles = {}
    for company, company_roles in companies_data.items():
        roles[company] = list(company_roles.keys())
    return companies, roles

# Test function
def test_skill_matcher():
    # Test with sample skills
    extracted_skills = ['Python', 'C++', 'Data Structures', 'Git']
    company = 'Google'
    role = 'Software Engineer'
    
    result = match_skills(extracted_skills, company, role)
    print("Match Result:", result)

if __name__ == "__main__":
    test_skill_matcher()