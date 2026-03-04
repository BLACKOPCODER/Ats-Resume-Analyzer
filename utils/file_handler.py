# utils/file_handler.py

import PyPDF2
import docx
from io import BytesIO

class FileHandler:
    """Handle file uploads and text extraction from various formats."""
    
    @staticmethod
    def extract_text_from_pdf(file):
        """
        Extract text from PDF file.
        
        Args:
            file: Uploaded PDF file
            
        Returns:
            str: Extracted text
        """
        try:
            pdf_reader = PyPDF2.PdfReader(BytesIO(file.read()))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
    
    @staticmethod
    def extract_text_from_docx(file):
        """
        Extract text from DOCX file.
        
        Args:
            file: Uploaded DOCX file
            
        Returns:
            str: Extracted text
        """
        try:
            doc = docx.Document(BytesIO(file.read()))
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
    
    @staticmethod
    def extract_text(file):
        """
        Extract text from uploaded file based on file type.
        
        Args:
            file: Uploaded file
            
        Returns:
            str: Extracted text
        """
        file_type = file.name.split('.')[-1].lower()
        
        if file_type == 'pdf':
            return FileHandler.extract_text_from_pdf(file)
        elif file_type in ['docx', 'doc']:
            return FileHandler.extract_text_from_docx(file)
        else:
            raise ValueError(f"Unsupported file format: {file_type}")