import json
import uuid

from sqlalchemy import text

from database.db import SessionLocal


class ChunkStorage:

    def __init__(self):
        self.session = SessionLocal()

    def save_document(
        self,
        card_name: str,
        issuer: str,
        document_type: str,
        source_url: str | None = None,
        effective_date=None
    ) -> str:

        document_id = str(uuid.uuid4())

        self.session.execute(
            text(
                """
                INSERT INTO card_documents
                (
                    document_id,
                    card_name,
                    issuer,
                    document_type,
                    effective_date,
                    source_url
                )
                VALUES
                (
                    :document_id,
                    :card_name,
                    :issuer,
                    :document_type,
                    :effective_date,
                    :source_url
                )
                """
            ),
            {
                "document_id": document_id,
                "card_name": card_name,
                "issuer": issuer,
                "document_type": document_type,
                "effective_date": effective_date,
                "source_url": source_url,
            },
        )

        self.session.commit()

        return document_id

    def save_chunks(
        self,
        document_id: str,
        chunks: list
    ):

        query = text(
            """
            INSERT INTO document_chunks
            (
                chunk_id,
                document_id,
                card_name,
                chunk_text,
                page_number,
                metadata_json,
                embedding
            )
            VALUES
            (
                :chunk_id,
                :document_id,
                :card_name,
                :chunk_text,
                :page_number,
                CAST(:metadata_json AS JSONB),
                CAST(:embedding AS vector)
            )
            """
        )

        for chunk in chunks:

            self.session.execute(
                query,
                {
                    "chunk_id": str(uuid.uuid4()),
                    "document_id": document_id,
                    "card_name": chunk.card_name,
                    "chunk_text": chunk.text,
                    "page_number": chunk.page_number,
                    "metadata_json": json.dumps(
                        chunk.to_metadata()
                    ),
                    "embedding": str(chunk.embedding),
                },
            )

        self.session.commit()

    def save_reward_rules(
        self,
        rules
    ):

        for rule in rules:

            self.session.execute(

                text(
                    """
                    INSERT INTO reward_rules (

                        rule_id,

                        card_name,

                        spend_category,

                        reward_type,

                        reward_rate,

                        reward_unit,

                        monthly_cap,

                        annual_cap,

                        exclusion_flag,

                        milestone_condition,

                        confidence_score

                    )

                    VALUES (

                        :rule_id,

                        :card_name,

                        :spend_category,

                        :reward_type,

                        :reward_rate,

                        :reward_unit,

                        :monthly_cap,

                        :annual_cap,

                        :exclusion_flag,

                        :milestone_condition,

                        :confidence_score
                    )
                    """
                ),

                {

                    "rule_id": str(uuid.uuid4()),

                    "card_name": rule.card_name,

                    "spend_category": rule.spend_category,

                    "reward_type": rule.reward_type,

                    "reward_rate": rule.reward_rate,

                    "reward_unit": rule.reward_unit,

                    "monthly_cap": rule.monthly_cap,

                    "annual_cap": rule.annual_cap,

                    "exclusion_flag": rule.exclusion_flag,

                    "milestone_condition": rule.milestone_condition,

                    "confidence_score": rule.confidence_score
                }
            )

        self.session.commit()

    def save_transfer_partners(
    self,
        partners
    ):

        for partner in partners:

            self.session.execute(

                text(
                    """
                    INSERT INTO transfer_partners (

                        partner_id,

                        card_name,

                        partner_name,

                        partner_type,

                        transfer_ratio,

                        minimum_points,

                        maximum_points,

                        effective_date,

                        source_chunk_id

                    )

                    VALUES (

                        :partner_id,

                        :card_name,

                        :partner_name,

                        :partner_type,

                        :transfer_ratio,

                        :minimum_points,

                        :maximum_points,

                        :effective_date,

                        :source_chunk_id
                    )
                    """
                ),

                {
                    "partner_id": str(uuid.uuid4()),
                    "card_name": partner.card_name,
                    "partner_name": partner.partner_name,
                    "partner_type": partner.partner_type,
                    "transfer_ratio": partner.transfer_ratio,
                    "minimum_points": partner.minimum_points,
                    "maximum_points": partner.maximum_points,
                    "effective_date": partner.effective_date,
                    "source_chunk_id": None
                }
            )

        self.session.commit()