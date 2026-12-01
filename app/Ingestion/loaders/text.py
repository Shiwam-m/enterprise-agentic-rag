import logfire 

def parse_text(file_path: str):
    """
    Parse plain text file.
    """
    with logfire.span("Text Parsing", filename=file_path):
        try: 
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e: 
            logfire.error(f"Text Parse Failed: {e}")
            raise e     

        # Why here (raise e ) in previous code not e.
        # How to try it 