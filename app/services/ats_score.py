class ATSScoreService:
    """
    Calculate an ATS score using skill match
    and TF-IDF similarity.
    """

    SKILL_WEIGHT = 0.60
    SIMILARITY_WEIGHT = 0.40

    @classmethod
    def calculate(
        cls,
        similarity_score: float,
        matched_skills: list[str],
        required_skills: list[str],
    ) -> float:

        if not required_skills:
            skill_match = 0

        else:
            skill_match = (
                len(matched_skills)
                / len(required_skills)
            ) * 100

        ats_score = (
            skill_match * cls.SKILL_WEIGHT
            + similarity_score * cls.SIMILARITY_WEIGHT
        )

        return round(ats_score, 2)