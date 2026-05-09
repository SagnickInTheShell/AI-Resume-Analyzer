"""
Resume Analyzer Module
Handles text extraction and analysis of resumes
"""
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK data (runs once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


class ResumeAnalyzer:
    """Analyzes resume content and generates insights"""
    
    # Common technical skills and categories
    TECHNICAL_SKILLS = {
        'Programming Languages': [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'swift',
            'kotlin', 'go', 'rust', 'typescript', 'r', 'matlab', 'scala', 'perl'
        ],
        'Web Technologies': [
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express',
            'django', 'flask', 'fastapi', 'rest api', 'graphql', 'webpack'
        ],
        'Databases': [
            'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'sqlite',
            'oracle', 'dynamodb', 'cassandra', 'firebase', 'sql', 'nosql'
        ],
        'Cloud & DevOps': [
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'ci/cd',
            'git', 'gitlab', 'github', 'terraform', 'ansible', 'cloudflare'
        ],
        'Data Science': [
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
            'pandas', 'numpy', 'matplotlib', 'seaborn', 'jupyter', 'nlp', 'computer vision'
        ],
        'Tools & Platforms': [
            'git', 'jira', 'confluence', 'slack', 'linux', 'windows', 'macos',
            'vim', 'vscode', 'intellij', 'postman', 'tableau', 'powerbi'
        ]
    }
    
    # Soft skills to look for
    SOFT_SKILLS = [
        'leadership', 'communication', 'teamwork', 'problem solving', 'project management',
        'agile', 'scrum', 'critical thinking', 'creativity', 'adaptability', 'time management'
    ]
    
    # Keywords that indicate certifications or education
    EDUCATION_KEYWORDS = [
        'bachelor', 'master', 'phd', 'diploma', 'certification', 'certified',
        'degree', 'associate', 'bootcamp', 'course', 'training'
    ]
    
    def __init__(self):
        self.resume_text = ""
        self.clean_text = ""
        
    def extract_email(self, text):
        """Extract email address from text"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        matches = re.findall(pattern, text)
        return matches[0] if matches else None
    
    def extract_phone(self, text):
        """Extract phone number from text"""
        pattern = r'\b(?:\+?1[-.]?)?(?:\(?([0-9]{3})\)?[-.]?)?([0-9]{3})[-.]?([0-9]{4})\b'
        matches = re.findall(pattern, text)
        return matches[0] if matches else None
    
    def extract_urls(self, text):
        """Extract URLs from text"""
        pattern = r'https?://[^\s]+'
        return re.findall(pattern, text)
    
    def preprocess_text(self, text):
        """Clean and preprocess resume text"""
        text = text.lower()
        text = re.sub(r'[\n\r]+', ' ', text)
        text = re.sub(r'[^\w\s@.-]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def extract_skills(self, text):
        """Extract technical and soft skills from resume"""
        clean_text = self.preprocess_text(text)
        tokens = word_tokenize(clean_text)
        
        found_skills = {
            'technical': {},
            'soft': []
        }
        
        # Extract technical skills by category
        for category, skills in self.TECHNICAL_SKILLS.items():
            for skill in skills:
                if skill in clean_text:
                    if category not in found_skills['technical']:
                        found_skills['technical'][category] = []
                    found_skills['technical'][category].append(skill.title())
        
        # Extract soft skills
        for skill in self.SOFT_SKILLS:
            if skill in clean_text:
                found_skills['soft'].append(skill.title())
        
        return found_skills
    
    def extract_keywords(self, text, top_n=15):
        """Extract most important keywords using TF-IDF"""
        clean_text = self.preprocess_text(text)
        
        try:
            vectorizer = TfidfVectorizer(max_features=top_n, stop_words='english')
            vectorizer.fit_transform([clean_text])
            keywords = vectorizer.get_feature_names_out()
            return list(keywords)
        except:
            # Fallback: return most common words
            stop_words = set(stopwords.words('english'))
            tokens = word_tokenize(clean_text)
            filtered_tokens = [w for w in tokens if w.isalnum() and w not in stop_words]
            most_common = Counter(filtered_tokens).most_common(top_n)
            return [word for word, _ in most_common]
    
    def detect_education(self, text):
        """Detect education/certification mentions"""
        clean_text = self.preprocess_text(text)
        education = []
        
        for keyword in self.EDUCATION_KEYWORDS:
            if keyword in clean_text:
                education.append(keyword.title())
        
        return list(set(education))
    
    def calculate_resume_score(self, text):
        """
        Calculate resume score based on various factors
        Score out of 100
        """
        score = 0
        max_score = 100
        
        clean_text = self.preprocess_text(text)
        
        # Contact information (20 points)
        if self.extract_email(text):
            score += 5
        if self.extract_phone(text):
            score += 5
        if self.extract_urls(text):
            score += 5
        
        # Content length and detail (15 points)
        word_count = len(clean_text.split())
        if 300 < word_count < 1500:
            score += 15
        elif word_count > 150:
            score += 10
        
        # Skills presence (20 points)
        skills = self.extract_skills(text)
        tech_skills_count = sum(len(v) if isinstance(v, list) else 0 
                               for v in skills['technical'].values())
        soft_skills_count = len(skills['soft'])
        
        if tech_skills_count > 0:
            score += min(15, tech_skills_count * 2)
        if soft_skills_count > 0:
            score += min(5, soft_skills_count)
        
        # Education/Certifications (15 points)
        education = self.detect_education(text)
        if education:
            score += min(15, len(education) * 3)
        
        # Keywords variety (15 points)
        keywords = self.extract_keywords(text, top_n=20)
        if keywords:
            score += min(15, len(keywords))
        
        # Action verbs (5 points)
        action_verbs = ['managed', 'developed', 'designed', 'implemented', 'led',
                       'created', 'built', 'achieved', 'improved', 'optimized']
        action_count = sum(1 for verb in action_verbs if verb in clean_text)
        if action_count > 0:
            score += min(5, action_count)
        
        # Quantifiable results (10 points)
        numbers = re.findall(r'\b\d+%|\b\d+x|\b\$\d+|increased\s+\d+', text, re.IGNORECASE)
        if numbers:
            score += min(10, len(numbers))
        
        return min(score, max_score)
    
    def generate_suggestions(self, text):
        """Generate improvement suggestions"""
        suggestions = []
        score_details = {}
        
        clean_text = self.preprocess_text(text)
        
        # Check contact information
        if not self.extract_email(text):
            suggestions.append("❌ Add email address")
            score_details['email'] = False
        else:
            score_details['email'] = True
            
        if not self.extract_phone(text):
            suggestions.append("❌ Add phone number")
            score_details['phone'] = False
        else:
            score_details['phone'] = True
        
        # Check for URLs/links
        if not self.extract_urls(text):
            suggestions.append("➕ Add links (LinkedIn, portfolio, GitHub)")
            score_details['links'] = False
        else:
            score_details['links'] = True
        
        # Check skills
        skills = self.extract_skills(text)
        tech_skills_count = sum(len(v) if isinstance(v, list) else 0 
                               for v in skills['technical'].values())
        if tech_skills_count < 5:
            suggestions.append("➕ Add more technical skills")
            score_details['tech_skills'] = False
        else:
            score_details['tech_skills'] = True
        
        if len(skills['soft']) < 3:
            suggestions.append("➕ Highlight more soft skills")
            score_details['soft_skills'] = False
        else:
            score_details['soft_skills'] = True
        
        # Check for quantifiable results
        numbers = re.findall(r'\b\d+%|\b\d+x|\b\$\d+', text)
        if len(numbers) < 2:
            suggestions.append("➕ Add quantifiable metrics and achievements")
            score_details['metrics'] = False
        else:
            score_details['metrics'] = True
        
        # Check action verbs
        action_verbs = ['managed', 'developed', 'designed', 'implemented', 'led']
        action_count = sum(1 for verb in action_verbs if verb in clean_text)
        if action_count < 3:
            suggestions.append("➕ Use strong action verbs (Managed, Developed, Led, etc.)")
            score_details['action_verbs'] = False
        else:
            score_details['action_verbs'] = True
        
        # Check education
        education = self.detect_education(text)
        if not education:
            suggestions.append("➕ Add education/certification details")
            score_details['education'] = False
        else:
            score_details['education'] = True
        
        # Check content length
        word_count = len(clean_text.split())
        if word_count < 150:
            suggestions.append("➕ Expand content (aim for 300+ words)")
            score_details['length'] = False
        else:
            score_details['length'] = True
        
        if not suggestions:
            suggestions.append("✅ Great resume! Consider reviewing for ATS compatibility.")
        
        return suggestions, score_details
    
    def analyze(self, text):
        """Complete resume analysis"""
        self.resume_text = text
        self.clean_text = self.preprocess_text(text)
        
        analysis = {
            'contact_info': {
                'email': self.extract_email(text),
                'phone': self.extract_phone(text),
                'urls': self.extract_urls(text)
            },
            'skills': self.extract_skills(text),
            'keywords': self.extract_keywords(text),
            'education': self.detect_education(text),
            'resume_score': self.calculate_resume_score(text),
            'suggestions': self.generate_suggestions(text)[0],
            'score_details': self.generate_suggestions(text)[1]
        }
        
        return analysis
