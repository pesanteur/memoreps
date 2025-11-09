"""PDF text extraction module."""

from typing import Optional
import pdfplumber


class PDFProcessor:
    """Extract text from PDF files."""

    @staticmethod
    def extract_text(pdf_path: str) -> str:
        """
        Extract all text from a PDF file.

        Args:
            pdf_path: Path to the PDF file.

        Returns:
            Extracted text as a string.

        Raises:
            FileNotFoundError: If PDF file doesn't exist.
            Exception: If PDF cannot be processed.
        """
        try:
            with pdfplumber.open(pdf_path) as pdf:
                text_parts = []
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)

                return "\n\n".join(text_parts)
        except FileNotFoundError:
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        except Exception as e:
            raise Exception(f"Failed to process PDF: {str(e)}")

    @staticmethod
    def extract_text_from_pages(
        pdf_path: str,
        start_page: Optional[int] = None,
        end_page: Optional[int] = None
    ) -> str:
        """
        Extract text from specific page range.

        Args:
            pdf_path: Path to the PDF file.
            start_page: Starting page number (0-indexed), None for first page.
            end_page: Ending page number (0-indexed), None for last page.

        Returns:
            Extracted text as a string.
        """
        try:
            with pdfplumber.open(pdf_path) as pdf:
                pages = pdf.pages[start_page:end_page]
                text_parts = []

                for page in pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)

                return "\n\n".join(text_parts)
        except Exception as e:
            raise Exception(f"Failed to extract text from pages: {str(e)}")
