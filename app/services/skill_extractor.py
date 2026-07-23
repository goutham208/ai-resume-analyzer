import json
import re
from pathlib import Path


class SkillExtractionService:
    """
    Extract technical skills from resume text.
    """

    def __init__(self):
        data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "skills.json"
        )

        with open(data_path, "r", encoding="utf-8") as file:
            self.skills = json.load(file)

        # Create lowercase lookup for case-insensitive matching
        self.skill_lookup = {
            skill.lower(): skill for skill in self.skills
        }


    def extract(self, text: str) -> list[str]:
        """
        Extract skills using whole-word matching.
        """

        text = text.lower()

        detected = []

        for lower_skill, original_skill in self.skill_lookup.items():

            pattern = r"\b" + re.escape(lower_skill) + r"\b"

            if re.search(pattern, text):
                detected.append(original_skill)

        return sorted(set(detected))