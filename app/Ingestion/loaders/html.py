from pathlib import Path
from bs4 import BeautifulSoup
import logfire


def parse_html(file_path: str) -> str:
    """
    Parse HTML content using BeautifulSoup. 
    Cleans scripts, styles and extracts readble test for RAG.
    """
    with logfire.span("HTML Parsing", filename=file_path):
        try:
            content = Path(file_path).read_text(encoding="utf-8", errors="ignore")
            soup = BeautifulSoup(content, "html.parser")

            # Remove non-content elements.
            for element in soup.find_all(["script", "style", "meta", "noscript"]):
                element.decompose()

            text = soup.get_text(separator="\n")
            lines = (line.strip() for line in text.splitlines())
            text_clean = "\n".join(line for line in lines if line)

            return text_clean

        except Exception:
            logfire.error("HTML Parse Failed", filename=file_path)
            raise
