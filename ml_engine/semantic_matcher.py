
from sentence_transformers import SentenceTransformer


class SemanticMatcher:
    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    ):
        """
        Load the pretrained Sentence Transformer model.
        """
        self.model = SentenceTransformer(model_name)

    
    def calculate_similarity(
        self,
        resume_text: str,
        job_description: str
    ) -> dict:

        if not isinstance(resume_text, str):
            raise TypeError("Resume text must be a string.")

        if not isinstance(job_description, str):
            raise TypeError("Job description must be a string.")

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        embeddings = self.model.encode(
            [resume_text, job_description],
            convert_to_tensor=True,
            normalize_embeddings=True
        )

        similarity = (embeddings[0] @ embeddings[1]).item()

        return {
            "cosine_similarity": round(similarity, 4)
        }

