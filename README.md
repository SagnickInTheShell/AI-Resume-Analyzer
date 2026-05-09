# AI Resume Analyzer

A lightweight, beginner-friendly web application that analyzes resumes and provides instant feedback with actionable suggestions. Built with Python, Flask, and modern UI/UX principles.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3%2B-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- **PDF Resume Upload**: Drag-and-drop or click-to-upload PDF resumes
- **Instant Analysis**: Get comprehensive resume analysis in 2-3 seconds
- **Resume Score**: ATS-friendly score out of 100 with interpretation
- **Contact Information Extraction**: Automatically detects email, phone, and portfolio links
- **Technical Skills Detection**: Identifies programming languages, frameworks, tools, and platforms
- **Soft Skills Recognition**: Detects leadership, communication, teamwork, and other soft skills
- **Keyword Extraction**: Visualizes top keywords using TF-IDF vectorization
- **Education Detection**: Identifies degrees, certifications, and training programs
- **Actionable Suggestions**: Provides specific, actionable recommendations for improvement
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Clean, intuitive interface with smooth animations
- **Privacy-Focused**: No data storage on servers - analysis happens locally

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, Flask 2.3+
- **PDF Processing**: PyPDF2
- **NLP**: NLTK, Scikit-learn
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Additional**: Werkzeug

## 📋 Requirements

- Python 3.8 or higher
- 50MB free disk space (for NLTK data downloads)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd ai-resume-analyzer
```

### 2. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- PyPDF2 (PDF text extraction)
- NLTK (natural language processing)
- scikit-learn (TF-IDF vectorization)
- python-dotenv (environment variables)

### 4. Run the Application

```bash
python app.py
```

The application will start at: **http://localhost:5000**

### 5. Open in Browser

Navigate to `http://localhost:5000` in your web browser.

## 📖 How to Use

1. **Upload Resume**: Drag a PDF file onto the upload area or click to browse
2. **Analyze**: Click the "Analyze Resume" button
3. **Review Results**: 
   - Check your resume score (0-100)
   - View extracted contact information
   - See detected technical and soft skills
   - Review top keywords
   - Read improvement suggestions
4. **Implement Suggestions**: Use the feedback to enhance your resume

## 📊 Resume Score Breakdown

The score is calculated based on:

| Factor | Points | Criteria |
|--------|--------|----------|
| Contact Info | 20 | Email, phone, links present |
| Content Length & Detail | 15 | 300-1500 words |
| Technical Skills | 20 | Variety and number of skills |
| Soft Skills | 5 | Leadership, communication, etc. |
| Education/Certifications | 15 | Degrees and certifications mentioned |
| Keywords & Metrics | 15 | Important keywords and quantifiable results |
| Action Verbs | 5 | Impact words (Managed, Developed, etc.) |
| Quantifiable Results | 10 | Metrics, percentages, achievements |

**Score Interpretation:**
- **80-100**: Excellent Resume! Ready for top opportunities
- **60-79**: Good Resume - Minor improvements recommended
- **40-59**: Room for Improvement - Follow suggestions
- **Below 40**: Needs Major Updates - Significant improvements needed

## 🎯 Key Findings

The analyzer extracts:

### Contact Information
- Email addresses
- Phone numbers
- Portfolio links (GitHub, LinkedIn, personal website)

### Technical Skills (By Category)
- **Programming Languages**: Python, Java, JavaScript, C++, etc.
- **Web Technologies**: React, Angular, Vue, Node.js, Django, Flask, etc.
- **Databases**: MySQL, PostgreSQL, MongoDB, Redis, etc.
- **Cloud & DevOps**: AWS, Azure, GCP, Docker, Kubernetes, etc.
- **Data Science**: Machine Learning, TensorFlow, PyTorch, etc.
- **Tools & Platforms**: Git, JIRA, VS Code, Docker, etc.

### Soft Skills
- Leadership, Communication, Teamwork, Problem Solving
- Project Management, Agile, Scrum, Critical Thinking, etc.

### Education & Certifications
- Degrees (Bachelor's, Master's, PhD)
- Professional certifications
- Bootcamp completion and training

## 📁 Project Structure

```
ai-resume-analyzer/
│
├── app.py                    # Main Flask application
├── resume_analyzer.py        # Resume analysis logic
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
│
├── templates/
│   └── index.html           # Main HTML template
│
└── static/
    └── style.css            # CSS styling
```

## 💡 Key Modules

### `app.py`
- Flask application setup
- Route definitions (/analyze, /health)
- PDF file handling
- Error management

### `resume_analyzer.py`
- `ResumeAnalyzer` class for analysis
- Text extraction and preprocessing
- Skill detection algorithms
- Score calculation logic
- Suggestion generation

### `templates/index.html`
- Single-page application interface
- Drag-and-drop upload
- Dynamic results rendering
- Responsive layout

### `static/style.css`
- Modern, responsive design
- Dark mode support ready
- Mobile-first approach
- Smooth animations

## 🔧 Customization

### Add More Skills
Edit the `TECHNICAL_SKILLS` dictionary in `resume_analyzer.py`:

```python
TECHNICAL_SKILLS = {
    'Your Category': ['skill1', 'skill2', 'skill3'],
    ...
}
```

### Adjust Score Weights
Modify the point values in `calculate_resume_score()` method.

### Customize UI Colors
Edit CSS variables in `static/style.css`:

```css
:root {
    --primary-color: #6366f1;
    --success-color: #10b981;
    --danger-color: #ef4444;
    ...
}
```

## 🐛 Troubleshooting

### Error: "Could not extract text from PDF"
- Ensure PDF is not encrypted or password-protected
- PDF should contain searchable text (not just images)
- Try a different PDF

### NLTK Data Missing
The app automatically downloads required NLTK data on first run. If issues persist:

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

### Port Already in Use
If port 5000 is busy, modify in `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Slow Analysis
- This is normal for first run (NLTK data processing)
- Subsequent analyses are faster
- Close other applications to free up resources

## 📈 Future Enhancements

- [ ] Support for DOCX and TXT formats
- [ ] ATS keyword comparison with job descriptions
- [ ] Resume formatting suggestions
- [ ] Export detailed report as PDF
- [ ] GitHub integration for portfolio analysis
- [ ] Machine learning-based score prediction
- [ ] Multi-language support
- [ ] Batch processing for multiple resumes
- [ ] API endpoint for integration
- [ ] Database for resume history

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📝 License

This project is open-source and available under the MIT License.

## 👨‍💻 Author

Created as a portfolio project for GitHub and GSSoC profile.

## 🎓 Learning Outcomes

This project demonstrates:
- Python web development with Flask
- NLP and text processing with NLTK
- PDF handling with PyPDF2
- Machine learning basics (TF-IDF)
- Frontend-backend integration
- Responsive web design
- Code organization and modularity
- API design principles
- Error handling and validation

## 📞 Support

For questions or issues:
1. Check the Troubleshooting section
2. Review code comments
3. Check Flask and NLTK documentation

## ⭐ If You Found This Helpful

- Star the repository
- Share with your network
- Use it as a portfolio project
- Suggest improvements

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Production Ready
