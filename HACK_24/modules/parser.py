import re
import pdfplumber
from docx import Document
import os

def extract_text_from_file(file_path):
    """
    Extract text from PDF or DOCX files
    """
    if file_path.endswith('.pdf'):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith('.docx'):
        return extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")

def extract_text_from_pdf(file_path):
    """
    Extract text from PDF file using pdfplumber
    """
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_text_from_docx(file_path):
    """
    Extract text from DOCX file using python-docx
    """
    text = ""
    try:
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        # Also extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"
    except Exception as e:
        print(f"Error reading DOCX: {e}")
    return text

def extract_skills(text):
    """
    Extract skills from resume text with improved pattern matching
    """
    # Comprehensive skill database
    all_skills = [
        # Programming Languages
        'Python', 'Java', 'JavaScript', 'C++', 'C#', 'Ruby', 'PHP', 'Swift', 'Kotlin',
        'TypeScript', 'Go', 'Rust', 'Scala', 'Perl', 'HTML', 'CSS', 'SQL',
        
        # Frameworks & Libraries
        'React', 'Angular', 'Vue', 'Node.js', 'Express', 'Django', 'Flask', 'Spring',
        'Spring Boot', 'React Native', 'jQuery', 'Bootstrap', 'TensorFlow', 'PyTorch',
        'Pandas', 'NumPy', 'SciPy', 'Matplotlib', 'Seaborn',
        
        # Databases
        'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'SQLite', 'Oracle', 'Cassandra',
        'Elasticsearch', 'DynamoDB',
        
        # Cloud & DevOps
        'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git', 'CI/CD',
        'Terraform', 'Ansible', 'Linux', 'Unix', 'Bash', 'Shell Scripting',
        
        # Data Science & AI
        'Machine Learning', 'Deep Learning', 'Data Science', 'Data Analysis',
        'Data Visualization', 'Statistics', 'Tableau', 'Power BI', 'Excel',
        'Natural Language Processing', 'Computer Vision',
        
        # Core CS Concepts
        'Algorithms', 'Data Structures', 'Object Oriented Programming', 'OOP',
        'Distributed Systems', 'System Design', 'Software Architecture',
        'Operating Systems', 'Computer Networks', 'Database Systems',
        
        # Web Technologies
        'REST API', 'GraphQL', 'Microservices', 'Web Services', 'JSON', 'XML',
        'Responsive Design', 'Web Performance',
        
        # Methodologies
        'Agile', 'Scrum', 'DevOps', 'Test Driven Development', 'TDD',
        
        # Soft Skills
        'Communication', 'Teamwork', 'Leadership', 'Problem Solving', 'Creativity',
        'Time Management', 'Adaptability', 'Critical Thinking', 'Collaboration'
    ]
    
    # Convert text to lowercase for case-insensitive matching
    text_lower = text.lower()
    
    found_skills = set()
    
    # Special handling for skills with special characters or multiple names
    skill_aliases = {
        'c++': ['c++', 'cpp', 'c plus plus', 'c\\+\\+'],
        'c#': ['c#', 'c sharp', 'c\\#'],
        '.net': ['.net', 'dotnet', '\\.net'],
        'node.js': ['node.js', 'nodejs', 'node'],
        'aws': ['aws', 'amazon web services'],
        'azure': ['azure', 'microsoft azure'],
        'gcp': ['gcp', 'google cloud platform'],
        'javascript': ['javascript', 'js'],
        'html': ['html', 'hypertext markup language'],
        'css': ['css', 'cascading style sheets'],
        'sql': ['sql', 'structured query language'],
        'oop': ['oop', 'object oriented programming'],
        'rest api': ['rest api', 'rest', 'restful'],
        'machine learning': ['machine learning', 'ml'],
        'data structures': ['data structures', 'dsa'],
        'algorithms': ['algorithms', 'algos'],
        'distributed systems': ['distributed systems', 'distributed computing']
    }
    
    # First, check for skills with special handling
    for skill, aliases in skill_aliases.items():
        for alias in aliases:
            if re.search(rf'\b{re.escape(alias)}\b', text_lower, re.IGNORECASE):
                found_skills.add(skill.title() if skill != 'c++' else 'C++')
                break
    
    # Then check all other skills
    for skill in all_skills:
        skill_lower = skill.lower()
        
        # Skip if already found or if it's a special case
        if skill_lower in skill_aliases:
            continue
            
        # Handle multi-word skills
        if ' ' in skill:
            # Look for the complete multi-word skill
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text, re.IGNORECASE):
                found_skills.add(skill)
        else:
            # Single word skills
            if re.search(rf'\b{re.escape(skill)}\b', text, re.IGNORECASE):
                found_skills.add(skill)
    
    # Extract from explicit skills section
    skills_from_section = extract_from_skills_section(text, all_skills)
    found_skills.update(skills_from_section)
    
    # Infer from context
    inferred_skills = infer_skills_from_context(text_lower)
    found_skills.update(inferred_skills)
    
    return list(found_skills)

def extract_from_skills_section(text, all_skills):
    """Extract skills from dedicated skills sections"""
    section_patterns = [
        r'(?i)skills?[:\n]+(.*?)(?:\n\n|\n[A-Z]|$)',
        r'(?i)technical skills?[:\n]+(.*?)(?:\n\n|\n[A-Z]|$)',
        r'(?i)technologies?[:\n]+(.*?)(?:\n\n|\n[A-Z]|$)',
        r'(?i)competencies?[:\n]+(.*?)(?:\n\n|\n[A-Z]|$)',
        r'(?i)expertise[:\n]+(.*?)(?:\n\n|\n[A-Z]|$)'
    ]
    
    found = set()
    
    for pattern in section_patterns:
        matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)
        for match in matches:
            # Clean the section text
            section_text = re.sub(r'[•\-*]', ' ', match)  # Remove bullet characters
            section_text = re.sub(r'\s+', ' ', section_text).strip()
            
            for skill in all_skills:
                if re.search(rf'\b{re.escape(skill)}\b', section_text, re.IGNORECASE):
                    found.add(skill)
    
    return found

def infer_skills_from_context(text_lower):
    """Infer skills from project/experience context"""
    context_patterns = {
        'C++': [r'c\+\+', r'cpp', r'c plus plus', r'stl', r'qt', r'boost'],
        'Data Structures': [r'data structures?', r'linked list', r'hash', r'tree', r'graph', r'queue', r'stack'],
        'Algorithms': [r'algorithms?', r'sort', r'search', r'dynamic programming', r'greedy', r'recursion'],
        'Distributed Systems': [r'distributed systems?', r'microservices', r'load balancing', r'sharding'],
        'Machine Learning': [r'machine learning', r'ml', r'neural network', r'deep learning'],
        'Web Development': [r'web app', r'website', r'frontend', r'backend', r'full stack'],
        'Database': [r'database', r'sql', r'query', r'index', r'transaction'],
        'Cloud': [r'cloud', r'aws', r'azure', r'gcp', r'deployment'],
        'DevOps': [r'devops', r'ci/cd', r'continuous integration', r'pipeline']
    }
    
    inferred = set()
    
    for skill, patterns in context_patterns.items():
        for pattern in patterns:
            if re.search(pattern, text_lower):
                inferred.add(skill)
                break
    
    return inferred

def parse_resume(file_path):
    """
    Main function to parse resume and extract skills
    """
    text = extract_text_from_file(file_path)
    skills = extract_skills(text)
    return skills, text

# Test the parser
if __name__ == "__main__":
    # Test with sample text containing the problematic skills
    test_text = """
    SKILLS:
    Programming: C++, Python, Java, JavaScript
    Technologies: Data Structures, Algorithms, Distributed Systems
    Databases: MySQL, MongoDB
    Tools: Git, Docker, Kubernetes
    
    EXPERIENCE:
    Developed distributed systems using C++ and implemented complex algorithms.
    Worked on data structures optimization and system design.
    Built web applications with Python and Django framework.
    """
    
    skills = extract_skills(test_text)
    print("Extracted skills:", skills)