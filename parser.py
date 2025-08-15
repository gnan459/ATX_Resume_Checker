from pdfminer.high_level import extract_text as pdf_text
import docx2txt
import tempfile

def extract_text(filebytes, filename):
    with tempfile.NamedTemporaryFile(delete=False, suffix=filename[-5:]) as tmp:
        tmp.write(filebytes)
        tmp.flush()
        if filename.endswith('.pdf'):
            return pdf_text(tmp.name)
        elif filename.endswith('.docx'):
            return docx2txt.process(tmp.name)
        else:
            return filebytes.decode('utf-8')