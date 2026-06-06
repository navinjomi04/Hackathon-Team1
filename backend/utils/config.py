import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_FILE = os.path.join(os.path.dirname(__file__), "..", "memory", "assistant_memory.db")
PDF_TEMP_DIR = os.path.join(BASE_DIR, "tmp")

os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
os.makedirs(PDF_TEMP_DIR, exist_ok=True)
