"""
AI Resume Analyzer - Main Flask Application
A lightweight tool to analyze resumes and generate insights
"""
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import PyPDF2
import os
from resume_analyzer import ResumeAnalyzer

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# Create Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(pdf_file):
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text() + "\n"
        
        if not text.strip():
            return None, "Could not extract text from PDF. Please ensure it's a valid PDF."
        
        return text, None
    except Exception as e:
        return None, f"Error reading PDF: {str(e)}"


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Analyze uploaded resume"""
    try:
        # Check if file is present
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Extract text from PDF
        text, error = extract_text_from_pdf(file)
        if error:
            return jsonify({'error': error}), 400
        
        # Analyze resume
        analyzer = ResumeAnalyzer()
        analysis = analyzer.analyze(text)
        
        # Format response
        response = {
            'success': True,
            'resume_score': analysis['resume_score'],
            'contact_info': analysis['contact_info'],
            'skills': analysis['skills'],
            'keywords': analysis['keywords'],
            'education': analysis['education'],
            'suggestions': analysis['suggestions'],
            'score_details': analysis['score_details']
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
