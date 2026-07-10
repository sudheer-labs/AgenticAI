
import fitz

from rag.models import PDFBlock


class PDFReader:

    @staticmethod
    def extract_blocks(pdf_path: str) -> list[PDFBlock]:

        document = fitz.open(pdf_path)

        blocks = []

        for page_idx in range(len(document)):

            page = document[page_idx]

            raw_blocks = page.get_text("blocks")

            for block in raw_blocks:

                text = block[4].strip()

                if len(text) < 20:
                    continue

                blocks.append(
                    PDFBlock(
                        text=text,
                        page_number=page_idx + 1
                    )
                )

        document.close()

        return blocks
