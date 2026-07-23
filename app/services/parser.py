from pathlib import Path

import fitz
from docx import Document


class ResumeParser:

    @staticmethod
    def parse(file_path: Path) -> str:

        extension = file_path.suffix.lower()

        if extension == ".pdf":
            return ResumeParser._parse_pdf(file_path)

        elif extension == ".docx":
            return ResumeParser._parse_docx(file_path)

        raise ValueError("Unsupported file format.")

    @staticmethod
    def _parse_pdf(file_path: Path) -> str:

        document = fitz.open(file_path)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    @staticmethod
    def _parse_docx(file_path: Path) -> str:

        document = Document(file_path)

        paragraphs = []

        for paragraph in document.paragraphs:
            paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)