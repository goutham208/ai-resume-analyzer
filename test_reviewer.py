from app.services.reviewer import ResumeReviewer

reviewer = ResumeReviewer()

resume = """
Python Developer with FastAPI, Docker, Git, SQL and REST API experience.
"""

job_description = """
Looking for a Backend Python Developer with FastAPI, Docker, Git,
SQL and AWS experience.
"""

review = reviewer.review(
    resume_text=resume,
    job_description=job_description,
)

print(review)