#!/usr/bin/env python
"""
Quick Start Script for AI Resume Analyzer
Run this to set up and start the application
"""

import subprocess
import sys
import os

def main():
    print("=" * 60)
    print("AI RESUME ANALYZER - QUICK START")
    print("=" * 60)
    print()
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8+ required")
        sys.exit(1)
    
    print("✓ Python version OK")
    print()
    
    # Install requirements
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed")
    except Exception as e:
        print(f"❌ Failed to install dependencies: {e}")
        sys.exit(1)
    
    print()
    print("=" * 60)
    print("🚀 STARTING APPLICATION")
    print("=" * 60)
    print()
    print("📱 Open your browser and go to: http://localhost:5000")
    print()
    print("Press CTRL+C to stop the server")
    print()
    print("=" * 60)
    
    # Run Flask app
    os.system(f"{sys.executable} app.py")

if __name__ == "__main__":
    main()
