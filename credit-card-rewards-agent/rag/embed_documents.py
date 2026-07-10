
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class EmbeddingGenerator:

    def __init__(self):

        self.client = OpenAI()

        self.model = os.getenv(
            "EMBEDDING_MODEL",
            "text-embedding-3-large"
        )

    def generate_batch(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        response = self.client.embeddings.create(
            model=self.model,
            input=texts
        )

        return [
            item.embedding
            for item in response.data
        ]
