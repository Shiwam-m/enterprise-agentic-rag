from app.config import settings
from langchain_groq import ChatGroq

print("Groq key loaded:", bool(settings.GROQ_API_KEY))

llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0,
)

try:
    response = llm.invoke(
        "Reply with exactly: Groq connection successful"
    )
    print("SUCCESS:", response.content)

except Exception as e:
    print("FAILED:", type(e).__name__)
    print("Error:", e)