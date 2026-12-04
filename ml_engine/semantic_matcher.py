import os


class SemanticMatcher:
    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
        backend: str | None = None,
    ):
        """
        Initialize semantic similarity matcher.

        Uses SentenceTransformer ('local') by default, or lightweight TF-IDF
        cosine similarity ('tfidf') for low-RAM free hosting environments.
        """
        self.backend = (backend or os.getenv("SEMANTIC_BACKEND", "local")).strip().lower()
        self.model = None

        if self.backend == "local":
            try:
                from sentence_transformers import SentenceTransformer

                self.model = SentenceTransformer(model_name)
            except ImportError:
                self.backend = "tfidf"
        elif self.backend != "tfidf":
            raise ValueError(f"Unsupported SEMANTIC_BACKEND: {self.backend}")

    def calculate_similarity(
        self,
        resume_text: str,
        job_description: str,
    ) -> dict:

        if not isinstance(resume_text, str):
            raise TypeError("Resume text must be a string.")

        if not isinstance(job_description, str):
            raise TypeError("Job description must be a string.")

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        if self.backend == "tfidf":
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.metrics.pairwise import cosine_similarity

            vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
            matrix = vectorizer.fit_transform([resume_text, job_description])
            similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])
            return {"cosine_similarity": round(similarity, 4)}

        embeddings = self.model.encode(
            [resume_text, job_description],
            convert_to_tensor=True,
            normalize_embeddings=True,
        )

        similarity = (embeddings[0] @ embeddings[1]).item()

        return {
            "cosine_similarity": round(similarity, 4),
        }
