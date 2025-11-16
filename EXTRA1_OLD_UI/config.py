import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = 'loan-verify-secret-key-2025'
    UPLOAD_FOLDER = 'uploads'
    DATABASE_URL = 'sqlite:///data/loan_verify.db'
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', 'AIzaSyBypcZBQt6JV4ohaKbalGa2E-gwSFXuvd4')
    GEMINI_MODEL = 'gemini-2.5-flash'
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB
