import PyPDF2

def extract_pdf_text(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    pdf_path = "task_Python Programming (1).pdf"
    text = extract_pdf_text(pdf_path)
    if text:
        print("PDF Content:")
        print("=" * 50)
        print(text)
    else:
        print("Failed to extract PDF content") 