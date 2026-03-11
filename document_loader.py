from pypdf import PdfReader


def extract_text(file):
    
    filename = file.filename
    
    if filename.endswith(".txt"):
        text = file.file.read().decode("utf-8")
        return text

    elif filename.endswith(".pdf"):
        
        reader = PdfReader(file.file)
        text = ""
        
        for page in reader.pages:
            text += page.extract_text()
        
        return text

    else:
        raise ValueError("Unsupported file format")

