from pathlib import Path
from fastapi import UploadFile
import shutil

UPLOAD_DIR = Path("uploads")

UPLOAD_DIR.mkdir(exist_ok=True)


class UploadService:

    @staticmethod
    def save_file(file: UploadFile) -> Path:

        file_path = UPLOAD_DIR / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return file_path