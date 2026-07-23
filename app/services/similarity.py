from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SimilarityService:
    """
    Compare resume and job description text using TF-IDF
    and cosine similarity.
    """

    @staticmethod
    def calculate(
        resume_text: str,
        jd_text: str,
    ) -> float:

        documents = [
            resume_text,
            jd_text,
        ]

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2],
        )[0][0]

        return round(similarity * 100, 2)