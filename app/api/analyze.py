from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.models.schemas import UploadResponse, ParseResponse
from app.services.upload_service import UploadService
from app.services.parser import ResumeParser
from app.utils.validators import (
    validate_file_size,
    validate_file_type,
)

from app.services.preprocessing import PreprocessingService
from app.services.skill_extractor import SkillExtractionService

router = APIRouter(
    prefix="/analyze",
    tags=["Resume Analyzer"],
)

from app.models.schemas import (
    UploadResponse,
    ParseResponse,
    JobDescriptionRequest,
    JobDescriptionResponse,
    MatchRequest,
    MatchResponse,
)

from app.services.similarity import SimilarityService
from app.services.matcher import SkillMatcherService
from app.services.ats_score import ATSScoreService
from app.services.analysis import AnalysisService

@router.post(
    "/upload",
    response_model=UploadResponse,
)
async def upload_resume(file: UploadFile = File(...)):

    if not validate_file_type(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed.",
        )

    content = await file.read()
    file_size = len(content)

    if not validate_file_size(file_size):
        raise HTTPException(
            status_code=400,
            detail="Maximum allowed file size is 5 MB.",
        )

    await file.seek(0)

    UploadService.save_file(file)

    return UploadResponse(
        filename=file.filename,
        file_type=Path(file.filename).suffix,
        file_size=file_size,
        message="Resume uploaded successfully.",
    )


@router.post(
    "/parse",
    response_model=ParseResponse,
)
async def parse_resume(file: UploadFile = File(...)):

    if not validate_file_type(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed.",
        )

    content = await file.read()
    file_size = len(content)

    if not validate_file_size(file_size):
        raise HTTPException(
            status_code=400,
            detail="Maximum allowed file size is 5 MB.",
        )

    await file.seek(0)

    file_path = UploadService.save_file(file)

    raw_text = ResumeParser.parse(file_path)

    cleaned_text = PreprocessingService.preprocess(raw_text)

    skill_extractor = SkillExtractionService()

    detected_skills = skill_extractor.extract(cleaned_text)

    return ParseResponse(
        filename=file.filename,
        raw_text=raw_text,
        cleaned_text=cleaned_text,
        detected_skills=detected_skills,
)

@router.post(
    "/job-description",
    response_model=JobDescriptionResponse,
)
async def analyze_job_description(
    request: JobDescriptionRequest,
):
    raw_text = request.job_description

    cleaned_text = PreprocessingService.preprocess(raw_text)

    skill_extractor = SkillExtractionService()

    detected_skills = skill_extractor.extract(cleaned_text)

    return JobDescriptionResponse(
        raw_text=raw_text,
        cleaned_text=cleaned_text,
        detected_skills=detected_skills,
    )

@router.post(
    "/match",
    response_model=MatchResponse,
)
async def match_resume(
    request: MatchRequest,
):
    return AnalysisService.analyze(
        resume_text=request.resume_text,
        job_description=request.job_description,
    )
    
    # Preprocess both texts
    resume_text = PreprocessingService.preprocess(
        request.resume_text
    )

    job_description = PreprocessingService.preprocess(
        request.job_description
    )

    # Calculate similarity
    similarity = SimilarityService.calculate(
        resume_text,
        job_description,
    )

    # Extract skills
    skill_extractor = SkillExtractionService()

    resume_skills = skill_extractor.extract(
        resume_text
    )

    jd_skills = skill_extractor.extract(
        job_description
    )

    # Compare skills
    result = SkillMatcherService.compare(
        resume_skills,
        jd_skills,
    )

    ats_score = ATSScoreService.calculate(
    similarity_score=similarity,
    matched_skills=result["matched_skills"],
    required_skills=jd_skills,
)

    return MatchResponse(
    similarity_score=similarity,
    ats_score=ats_score,
    matched_skills=result["matched_skills"],
    missing_skills=result["missing_skills"],
    extra_skills=result["extra_skills"],
)