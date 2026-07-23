import math

class EmbeddingService:
    """
    Generate Gemini embeddings and compute cosine similarity.
    """

    def __init__(self):
        from app.core.gemini import GeminiClient

        self.client = GeminiClient.get_client()

    @staticmethod
    def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
        dot = sum(a * b for a, b in zip(vec1, vec2))

        mag1 = math.sqrt(sum(a * a for a in vec1))
        mag2 = math.sqrt(sum(b * b for b in vec2))

        if mag1 == 0 or mag2 == 0:
            return 0.0

        return dot / (mag1 * mag2)

    def calculate(
        self,
        resume_text: str,
        job_description: str,
    ) -> float:

        resume_embedding = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=resume_text,
        )

        jd_embedding = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=job_description,
        )

        similarity = self.cosine_similarity(
            resume_embedding.embeddings[0].values,
            jd_embedding.embeddings[0].values,
        )

        return round(similarity * 100, 2)