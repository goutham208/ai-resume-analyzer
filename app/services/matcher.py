class SkillMatcherService:
    """
    Compare resume skills with job description skills.
    """

    @staticmethod
    def compare(
        resume_skills: list[str],
        jd_skills: list[str],
    ) -> dict:

        resume_set = set(resume_skills)
        jd_set = set(jd_skills)

        matched = sorted(resume_set & jd_set)

        missing = sorted(jd_set - resume_set)

        extra = sorted(resume_set - jd_set)

        return {
            "matched_skills": matched,
            "missing_skills": missing,
            "extra_skills": extra,
        }