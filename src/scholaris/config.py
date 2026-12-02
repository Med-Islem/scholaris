"""Central configuration for Scholaris.

Every setting (paths, limits, security parameters) lives here so that
changing a value means editing a single line.
"""
from pathlib import Path

APP_NAME = "Scholaris"

# --- Paths -------------------------------------------------------------
# This file is <root>/src/scholaris/config.py, so parents[2] is <root>.
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "scholaris.db"
UPLOAD_DIR = DATA_DIR / "uploads"

# --- File uploads (NFR-S5) --------------------------------------------
ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB in bytes

# --- Accounts and security (FR-U6, FR-U7, NFR-S1) -----------------------
ROLES = ("enseignant", "etudiant")
PBKDF2_ITERATIONS = 600_000
MAX_FAILED_LOGINS = 5
LOCKOUT_MINUTES = 5
TEACHER_INVITE_CODE = "CHANGE-ME-2026"  # change before the demo

# --- Text limits (NFR-S8) ---------------------------------------------
MAX_TEXT_LENGTH = 2000