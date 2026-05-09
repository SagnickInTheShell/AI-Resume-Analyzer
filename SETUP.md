# SETUP GUIDE - AI Resume Analyzer

## Quick Start (2 Minutes)

### Windows:
```bash
# 1. Open Command Prompt and navigate to project folder
cd path\to\ai-resume-analyzer

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run application
python app.py
```

### macOS / Linux:
```bash
# 1. Navigate to project folder
cd path/to/ai-resume-analyzer

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run application
python app.py
```

### Alternative: Use Quick Start Script (Windows Only)
```bash
python quickstart.py
```

---

## Access the Application

**After running the app, open your browser and go to:**
```
http://localhost:5000
```

---

## What Each File Does

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application (backend) |
| `resume_analyzer.py` | Resume analysis logic & algorithms |
| `templates/index.html` | User interface (frontend) |
| `static/style.css` | Styling and layout |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `quickstart.py` | One-click setup script |

---

## Project Features Overview

✅ **Upload & Extract**: Drag-drop PDF resumes  
✅ **Smart Analysis**: Extract text from any PDF  
✅ **Skill Detection**: Identify 100+ technical skills  
✅ **Score Generation**: ATS-friendly resume score (0-100)  
✅ **Actionable Suggestions**: Specific recommendations  
✅ **Modern UI**: Beautiful, responsive interface  
✅ **Privacy First**: No data stored on servers  

---

## Troubleshooting

### Issue: "pip: command not found"
**Solution**: Use `pip3` instead on macOS/Linux

### Issue: Port 5000 already in use
**Solution**: Edit port in `app.py` line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5001 to another number
```

### Issue: NLTK data missing
**Solution**: Download manually:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

### Issue: Cannot read PDF
**Solution**: 
- Ensure PDF is not encrypted
- PDF should contain text (not just images)
- Try uploading a different PDF

---

## How to Use

1. **Open Application**: Go to http://localhost:5000
2. **Upload Resume**: Drag PDF or click to browse
3. **Analyze**: Click "Analyze Resume" button
4. **Review Results**: Check score and suggestions
5. **Improve**: Implement the recommendations

---

## Dependencies Explained

| Package | Purpose |
|---------|---------|
| Flask | Web framework for backend |
| PyPDF2 | Extract text from PDF files |
| NLTK | Natural Language Processing |
| scikit-learn | Machine Learning (TF-IDF) |
| Werkzeug | Flask utilities |

---

## Tips for Best Results

- Use a **single-page resume** for best extraction
- Ensure resume has **clear structure** (not scanned image)
- Include **contact information** (email, phone)
- List **specific technologies and tools**
- Use **action verbs** (Managed, Developed, Led)
- Add **quantifiable metrics** (increased by 25%, etc.)

---

## Next Steps

- ✨ Implement suggestions from the analyzer
- 🔧 Customize skill categories in `resume_analyzer.py`
- 🎨 Modify colors in `static/style.css`
- 📤 Deploy to GitHub for portfolio
- 🚀 Consider deploying to free hosting (Render, Heroku)

---

## Deployment

To deploy this project:

### Option 1: Heroku (Free)
```bash
pip install gunicorn
echo "web: gunicorn app:app" > Procfile
```

### Option 2: Render (Free)
- Push to GitHub
- Connect GitHub repo to Render
- Deploy with one click

### Option 3: PythonAnywhere (Free Tier)
- Upload files
- Set up virtual environment
- Configure web app

---

## Support

For issues:
1. Check this guide
2. Read README.md
3. Review code comments
4. Check Flask documentation

---

**Ready to analyze your resume? Start the app now!** 🚀
