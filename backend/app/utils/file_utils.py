from pypdf import PdfReader

def extract_text(upload_file):
    reader = PdfReader(upload_file.file)  # <-- FIX
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
