
from document_processor import process_pdf, collection

print("Starting PDF test...")

file_path = "sample.pdf"

with open(file_path, "rb") as f:
    pdf_bytes = f.read()

print("PDF loaded successfully")

try:
    count = process_pdf("sample.pdf", pdf_bytes)

    print("Processing function returned:", count)

    print("Checking ChromaDB...")

    print("Stored chunks:", collection.count())

except Exception as e:
    print("ERROR:", repr(e))