import os


def load_pdf(file_path: str) -> str:
    """Extract text from a PDF file path."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    try:
        from PyPDF2 import PdfReader

        reader = PdfReader(file_path)
        text_parts = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(text_parts).strip()
    except ImportError:
        raise RuntimeError(
            "PyPDF2 is required to load PDF files. Install it with `pip install PyPDF2`."
        )
