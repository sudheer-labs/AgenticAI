from rag.ingest_pdfs import PDFIngestor

ingestor = PDFIngestor()

ingestor.ingest(
    "data/raw_pdfs/amex_platinum/amex.pdf"
    # "data/raw_pdfs/amazon_pay_icici/amazon.pdf"
    # "data/raw_pdfs/axis_atlas/atlas.pdf"
)

# from pathlib import Path

# pdf_dir = Path("data/raw_pdfs")

# for pdf_file in pdf_dir.glob("*.pdf"):

#     ingestor.ingest(pdf_file)

