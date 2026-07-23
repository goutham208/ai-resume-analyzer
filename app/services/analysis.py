from app.models.schemas import MatchResponse
from app.services.preprocessing import PreprocessingService
from app.services.skill_extractor import SkillExtractionService
from app.services.similarity import SimilarityService
from app.services.matcher import SkillMatcherService
from app.services.ats_score import ATSScoreService
from app.services.embedding import EmbeddingService
from app.services.reviewer import ResumeReviewer

class AnalysisService:
    """
    Orchestrates the complete resume analysis workflow.
    """

    @staticmethod
    def analyze(
        resume_text: str,
        job_description: str,
    ) -> MatchResponse:

        # Preprocess
        cleaned_resume = PreprocessingService.preprocess(
            resume_text
        )

        cleaned_jd = PreprocessingService.preprocess(
            job_description
        )

        # Extract Skills
        extractor = SkillExtractionService()

        resume_skills = extractor.extract(
            cleaned_resume
        )

        jd_skills = extractor.extract(
            cleaned_jd
        )

        # Similarity
        similarity = SimilarityService.calculate(
            cleaned_resume,
            cleaned_jd,
        )

        embedding_service = EmbeddingService()

        embedding_similarity = embedding_service.calculate(
            cleaned_resume,
            cleaned_jd,
        )

        reviewer = ResumeReviewer()

        ai_review = reviewer.review(
            resume_text=resume_text,
            job_description=job_description,
        )
        # Skill Matching
        result = SkillMatcherService.compare(
            resume_skills,
            jd_skills,
        )

        # ATS Score
        ats_score = ATSScoreService.calculate(
            similarity_score=similarity,
            matched_skills=result["matched_skills"],
            required_skills=jd_skills,
        )

        return MatchResponse(
            tfidf_similarity=similarity,
            semantic_similarity=embedding_similarity,
            ats_score=ats_score,
            matched_skills=result["matched_skills"],
            missing_skills=result["missing_skills"],
            extra_skills=result["extra_skills"],
            ai_review=ai_review,
        )