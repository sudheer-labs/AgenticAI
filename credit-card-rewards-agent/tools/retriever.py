from sqlalchemy import text

from database.db import SessionLocal


class Retriever:

    def __init__(self):

        self.session = SessionLocal()

    def semantic_search(
        self,
        query: str,
        top_k: int = 5
    ):

        sql = """
        SELECT
            card_name,
            chunk_text,
            metadata_json
        FROM document_chunks
        ORDER BY embedding <=> CAST(:embedding AS vector)
        LIMIT :top_k
        """

        # Use your existing embedding code here.

        pass

    def get_reward_rules(

        self,

        spend_category: str,

        cards: list[str] | None = None
    ):

        sql = """
        SELECT *
        FROM reward_rules
        WHERE spend_category = :category
        """

        params = {

            "category": spend_category
        }

        if cards:

            placeholders = []

            for idx, card in enumerate(cards):

                key = f"card_{idx}"

                placeholders.append(f":{key}")

                params[key] = card

            sql += f"""

            AND card_name IN (

                {",".join(placeholders)}

            )
            """

        results = self.session.execute(

            text(sql),

            params
        )

        return [

            dict(row._mapping)

            for row in results
        ]

    def get_transfer_partners(

        self,

        card_name: str
    ):

        sql = """
        SELECT *
        FROM transfer_partners
        WHERE card_name = :card_name
        """

        results = self.session.execute(

            text(sql),

            {

                "card_name": card_name
            }
        )

        return [

            dict(row._mapping)

            for row in results
        ]