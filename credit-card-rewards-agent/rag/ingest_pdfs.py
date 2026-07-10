
from pathlib import Path

from rag.embed_documents import EmbeddingGenerator
from rag.pdf_reader import PDFReader
from rag.semantic_chunker import SemanticChunker
from rag.utils import cosine_similarity
from rag.storage import ChunkStorage
from rag.extract_reward_rules import (
    RewardRuleExtractor
)



SIMILARITY_THRESHOLD = 0.90


CARD_CONFIG = {

    "axis_atlas": {
        "card_name": "Axis Atlas",
        "issuer": "Axis"
    },

    "amex_platinum": {
        "card_name": "Amex Platinum",
        "issuer": "American Express"
    },

    "amazon_pay_icici": {
        "card_name": "Amazon Pay ICICI",
        "issuer": "ICICI"
    }
}


class PDFIngestor:

    def __init__(self):

        self.chunker = SemanticChunker()
        self.embedder = EmbeddingGenerator()
        self.storage = ChunkStorage()
        self.rule_extractor = RewardRuleExtractor()

    def semantic_merge(self, chunks):

        if not chunks:
            return []

        embeddings = self.embedder.generate_batch(
            [chunk.text for chunk in chunks]
        )

        for chunk, embedding in zip(
            chunks,
            embeddings
        ):
            chunk.embedding = embedding

        merged = []

        current = chunks[0]

        for next_chunk in chunks[1:]:

            similarity = cosine_similarity(
                current.embedding,
                next_chunk.embedding
            )

            should_merge = (

                similarity >= SIMILARITY_THRESHOLD

                and

                current.section
                ==
                next_chunk.section

                and

                current.page_number
                ==
                next_chunk.page_number
            )

            if should_merge:

                current.text += (
                    "\n\n"
                    + next_chunk.text
                )

            else:

                merged.append(
                    current
                )

                current = next_chunk

        merged.append(
            current
        )

        return merged

    def ingest(
        self,
        pdf_path: str
    ):

        pdf_path = Path(pdf_path)

        config = CARD_CONFIG[
            pdf_path.parent.name
        ]

        blocks = PDFReader.extract_blocks(
            str(pdf_path)
        )

        chunks = self.chunker.split(
            blocks=blocks,
            card_name=config["card_name"],
            issuer=config["issuer"]
        )

        merged_chunks = self.semantic_merge(
            chunks
        )

        print(
            f"Original chunks: {len(chunks)}"
        )

        print(
            f"Merged chunks: {len(merged_chunks)}"
        )

        document_id = self.storage.save_document(

        card_name=config["card_name"],
        issuer=config["issuer"],
        document_type="reward_program",
        source_url=str(pdf_path)
        )

        self.storage.save_chunks(
            document_id=document_id,
            chunks=merged_chunks
        )
        IMPORTANT_WORDS = [
            "reward",
            "mile",
            "travel",
            "hotel",
            "flight",
            "cashback",
            "milestone",
            "partner",
            "transfer"
        ]

        all_rules = []

        all_partners = []

        for chunk in merged_chunks:

            if not any(

                word in chunk.text.lower()

                for word in IMPORTANT_WORDS
            ):

                continue

            rules, partners = (

                self.rule_extractor.extract(

                    chunk.text,

                    chunk.card_name
                )
            )

            all_rules.extend(rules)

            all_partners.extend(partners)

        self.storage.save_reward_rules(
            all_rules
        )

        self.storage.save_transfer_partners(
            all_partners
        )

        print(f"Saved {len(merged_chunks)} chunks")

        return merged_chunks


if __name__ == "__main__":

    ingestor = PDFIngestor()

    pdfs = Path(
        "data/raw_pdfs"
    ).rglob("*.pdf")

    for pdf in pdfs:

        ingestor.ingest(
            str(pdf)
        )
