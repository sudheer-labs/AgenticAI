
import re

from rag.models import Chunk, PDFBlock


class SemanticChunker:

    MAX_CHUNK_SIZE = 1000

    SECTION_PATTERNS = [

    r"reward[s]?",
    r"reward points?",
    r"edge miles?",
    r"milestone benefits?",
    r"airport lounge",
    r"fuel surcharge",
    r"fees?",
    r"charges?",
    r"annual fee",
    r"renewal fee",
    r"exclusions?",
    r"transfer partners?",
    r"insurance",
    r"cashback",
    r"welcome benefits?",
    r"spend exclusions?",
    r"travel benefits?",
    r"tier benefits?",
    r"points transfer"
]

    def _detect_section(
        self,
        text: str
    ) -> str:

        lower = text.lower()

        for pattern in self.SECTION_PATTERNS:

            if re.search(pattern, lower):
                return pattern

        return "general"

    def split(
        self,
        blocks: list[PDFBlock],
        card_name: str,
        issuer: str
    ) -> list[Chunk]:

        chunks = []

        current_text = []

        previous_section = "root"

        current_section = "general"

        current_page = 1

        for block in blocks:

            new_section = self._detect_section(
                block.text
            )

            should_split = (
                new_section != current_section
                or
                len(
                    "\n".join(current_text)
                ) > self.MAX_CHUNK_SIZE
            )

            if should_split:

                if current_text:

                    chunks.append(
                        Chunk(
                            text="\n".join(current_text),
                            page_number=current_page,
                            section=current_section,
                            previous_section=previous_section,
                            card_name=card_name,
                            issuer=issuer
                        )
                    )

                current_text = [block.text]

                previous_section = current_section

                current_section = new_section

                current_page = block.page_number

            else:

                current_text.append(
                    block.text
                )

        if current_text:

            chunks.append(
                Chunk(
                    text="\n".join(current_text),
                    page_number=current_page,
                    section=current_section,
                    previous_section=previous_section,
                    card_name=card_name,
                    issuer=issuer
                )
            )

        return chunks
