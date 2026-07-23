from pydantic import BaseModel


class UploadResponse(BaseModel):
    filename: str
    file_type: str
    file_size: int
    message: str
class ParseResponse(BaseModel):
    filename: str
    raw_text: str
    cleaned_text: str
    detected_skills: list[str]  
class PreprocessResponse(BaseModel):
    filename: str
    raw_text: str
    cleaned_text: str    
class JobDescriptionRequest(BaseModel):
    job_description: str
class JobDescriptionResponse(BaseModel):
    raw_text: str
    cleaned_text: str
    detected_skills: list[str]        
class MatchRequest(BaseModel):
    resume_text: str
    job_description: str    
class MatchResponse(BaseModel):
    tfidf_similarity: float
    semantic_similarity: float
    ats_score: float

    matched_skills: list[str]
    missing_skills: list[str]
    extra_skills: list[str]

    ai_review: str