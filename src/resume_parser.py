import os

def extract_text(uploaded_file):
    """
    uploaded_file can be:
    - Streamlit UploadedFile (has .name)
    - OR file path string (like "temp/Vishal.docx")
    Dono chalega ab
    """
    # Agar string path aaya hai toh usse file_name nikal lo
    if isinstance(uploaded_file, str):
        file_path = uploaded_file
        file_name = os.path.basename(file_path)
        # File ko read karo
        with open(file_path, "rb") as f:
            file_bytes = f.read()
        # Ab isko file jaisa banao
        import io
        uploaded_file = io.BytesIO(file_bytes)
        uploaded_file.name = file_name

    file_name = uploaded_file.name.lower()

    text = ""

    # DOCX
    if file_name.endswith(".docx"):
        import docx
        # BytesIO ko start se padho
        uploaded_file.seek(0)
        doc = docx.Document(uploaded_file)
        for para in doc.paragraphs:
            text += para.text + "\n"
        # Tables bhi padho
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"

    # PDF
    elif file_name.endswith(".pdf"):
        import fitz  # PyMuPDF
        uploaded_file.seek(0)
        pdf_bytes = uploaded_file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        for page in doc:
            text += page.get_text() + "\n"

    else:
        # Plain text try karo
        try:
            uploaded_file.seek(0)
            text = uploaded_file.read().decode("utf-8", errors="ignore")
        except:
            text = ""

    return text