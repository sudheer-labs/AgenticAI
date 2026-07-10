from sqlalchemy import text

from database.db import SessionLocal
from rag.embed_documents import EmbeddingGenerator
from tools.rule_validator import RuleValidator


class Retriever:

    def __init__(self):

        self.session = SessionLocal()

        self.embedder = EmbeddingGenerator()

    def search(
    self,
    query: str,
    card_name: str,
    top_k: int = 5,
    section: str | None = None
    ):

        query_embedding = self.embedder.generate_batch(
            [query]
        )[0]
        section = RuleValidator.infer_section(query)
        sql_query = """
        SELECT

            chunk_id,
            card_name,
            chunk_text,
            page_number,
            metadata_json,

            embedding <=> CAST(
                :query_embedding AS vector
            ) AS distance

        FROM document_chunks

        WHERE card_name = :card_name
        """

        params = {

            "query_embedding": str(query_embedding),

            "card_name": card_name,

            "top_k": top_k
        }

        if section:

            sql_query += """

            AND metadata_json->>'section' = :section
            """

            params["section"] = section

        sql_query += """

        ORDER BY embedding <=> CAST(
            :query_embedding AS vector
        )

        LIMIT :top_k
        """

        results = self.session.execute(

            text(sql_query),

            params
        )

        return results.fetchall()

    def close(self):

        self.session.close()