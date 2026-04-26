"""
Vercel serverless entry point for DiabetesMeal AI.
Imports the Flask app from the parent directory.
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

# Vercel looks for a variable named 'handler' (or 'app' / 'application')
handler = app
