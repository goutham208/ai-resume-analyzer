import re


class PreprocessingService:
    """
    Service responsible for cleaning extracted resume text.
    """

    @staticmethod
    def preprocess(text: str) -> str:
        """
        Clean and normalize extracted resume text.
        """

        # Convert to lowercase
        text = text.lower()

        # Replace newlines and tabs with spaces
        text = re.sub(r"[\n\r\t]+", " ", text)

        # Remove special characters
        text = re.sub(r"[^a-z0-9\s]", " ", text)

        # Collapse multiple spaces
        text = re.sub(r"\s+", " ", text)

        return text.strip()