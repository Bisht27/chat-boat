import os
from pathlib import Path
from dotenv import load_dotenv

# --------------------------------------------------
# Base Directory
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv(BASE_DIR / ".env")

class Config:
    """
    Application Configuration
    """

    # Flask
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "geminigpt-secret-key"
    )

    # Gemini
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    GEMINI_MODEL = "gemini-2.5-flash"

    # Database
    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{BASE_DIR / 'instance' / 'geminigpt.db'}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Uploads
    UPLOAD_FOLDER = BASE_DIR / "uploads"

    # Exports
    EXPORT_FOLDER = BASE_DIR / "exports"

    # Max Upload Size (20MB)
    MAX_CONTENT_LENGTH = 20 * 1024 * 1024


# --------------------------------------------------
# Create Required Folders
# --------------------------------------------------

Config.UPLOAD_FOLDER.mkdir(exist_ok=True)

Config.EXPORT_FOLDER.mkdir(exist_ok=True)

(BASE_DIR / "instance").mkdir(exist_ok=True)