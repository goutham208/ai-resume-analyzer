from google import genai
from app.core.config import settings


class ResumeReviewer:

    def __init__(self):
        from app.core.gemini import GeminiClient

        self.client = GeminiClient.get_client()

    def review(
        self,
        resume_text: str,
        job_description: str,
    ) -> str:

        prompt = f"""
You are an experienced technical recruiter with 20 years of hiring experience.

Analyze the following resume against the given job description.

Resume:
{resume_text}

Job Description:
{job_description}

Generate a professional review with the following sections:

1. Overall Assessment

2. Strengths

3. Weaknesses

4. Missing Skills

5. Recommendations

Keep the response concise and professional.
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return response.text