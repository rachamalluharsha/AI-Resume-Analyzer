
import pymupdf as fitz # PyMuPDF
from docx import Document
import os


def extract_text_from_pdf(file_path):
    """Extract text from a PDF resume."""

    try:
        document = fitz.open(file_path)
        extracted_text = ""

        for page in document:
            extracted_text += page.get_text() + "\n"

        document.close()
        return extracted_text.strip()

    except Exception as error:
        raise ValueError(f"PDF extraction failed: {error}")


def extract_text_from_docx(file_path):
    """Extract text from a Word resume."""

    try:
        document = Document(file_path)

        extracted_text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

        return extracted_text.strip()

    except Exception as error:
        raise ValueError(f"DOCX extraction failed: {error}")


def extract_resume_text(file_path):
    """Identify file type and extract resume text."""

    if not os.path.isfile(file_path):
        raise FileNotFoundError("Resume file not found.")

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
