import logfire 
from pypdf import PdfReader

def parse_pdf(file_path: str) -> str: 
    """
    Extract text from a PDF locally using pypdf. 
    Falls back to pdfPlumber for pages that  yield not text (e.g. image-heavy pages.)
    """

    with logfire.span("PDF Parsing (local)", filename=file_path):
        try: 
            reader = PdfReader(file_path)
            print("----------------- PDFReader START --------------------")
            print(reader)
            print("----------------- PDFReader END --------------------")
            total_pages = len(reader.pages)
            logfire.info(f"PDF has {total_pages} pages.")

            text_parts: list[str] = []
            blank_pages: list[int] = []

            for i, page in enumerate[PageObject](reader.pages):
                text = page.extract_text() or ""
                if text.strip():
                    text_parts.append(text) 
                else:
                    blank_pages.append(i + 1)

            
            # Fallback: use pdfplumber for any pages pypdf returned blank - 
            # - - pdfplumber is a popular Python library used to extract detailed text, tables, images, and layout details from PDF files with high precision. 
            if blank_pages: 
                logfire.info(f"pdf returned blank on pages {blank_pages} - retrying with pdfPlumber.")
                try: 
                    import pdfplumber
                    with pdfplumber.open(file_path) as pdf: 
                        for page_num in blank_pages: 
                            page = pdf.pages[page_num - 1]  
                            fallback_text = page.extract_text() or ""
                            if fallback_text.strip():
                                text_parts.append(fallback_text)

                except Exception as plumber_err: 
                    logfire.warning(f"pdfplumber fallback failed: {plumber_err}")

            full_text = "\n".join(text_parts)

            if not full_text.strip():
                logfire.warning(f"No text rxtracted from {file_path}. FIle maybe fully imaages based.")
            else: 
                logfire.info(f"Extracted {len(full_text)} characters from {file_path}.")

            return full_text

        except Exception as e:
            logfire.error(f"PDF Parse Failed for {file_path}: {e}")
            raise  # WHy not raise anything and what is the bydefault method.
