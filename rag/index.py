from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
pdf_path = Path(__file__).parent/"rag/recent:/0dd2823566363809a9536b8d68f7e469.pdf"

loader= PyPDFLoader(file_path=pdf_path)
docs= loader.load()

print(docs[2])