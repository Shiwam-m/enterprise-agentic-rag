from typing import List 
import logfire 


def chunk_text(text:str, chunk_size:int=1500) -> List[str]:
    """
    Simple semantic chunker that split by paragraphs. 
    Ensures chunk do not exceed the specified size.
    """

    with logfire.span("Text CHunking", text_length=len(text)):
        if not text.split():
            return []

        paragraphs = text.split("\n\n")
        print("--" * 20)
        print(paragraphs)
        print("--" * 20)

        chunks = []
        current_chunk = ""

        for p in paragraphs:
            if len(current_chunk) + len(p) < chunk_size:
                current_chunk +=p + "\n\n"
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = p + "\n\n"

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        valid_chunks = [c for c in chunks if c.strip()]
        logfire.info(f"Generated {len(valid_chunks)} chunks")
        print("--" * 20)
        print(valid_chunks)

        return valid_chunks



text = """
My name is Rahul.  I am learning Python.
Python is a programming language. It is easy to start learning.
I am currently learning strings, lists, loops, and functions.
After Python, I want to learn AI and machine learning.,    
"""
chunk_size = 100


result = chunk_text(text, chunk_size)
print(result)