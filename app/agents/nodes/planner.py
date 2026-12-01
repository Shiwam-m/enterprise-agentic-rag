from app.agents.state import AgentState 
from app.config import settings 
from langchain_groq import ChatGroq
import logfire
import os 


# llm = ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_MODEL)

if not settings.GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY is missing. Check your project-root .env file."
    )

# llm = ChatGroq(
#     api_key=settings.GROQ_API_KEY,
#     model="llama-3.3-70b-versatile",
#     temperature=0,
# )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

def planner_node(state: AgentState):
    """
    The Planner determines if a search is needed based on the ENTIRE 
    """

    # Get the conversation history (excluding the latest messages)
    # history = ""
    # for msg in state["messages"][:-1]:
    #     role = "User" if msg["role"] == "user" else "Assistant"
    #     history += f"{role}: {msg['content']}\n"

    # user_message = state["messages"][-1]["content"] if state["messages"] else ""


    messages = state.get("messages", [])

    history = "\n".join(
        f"{message.get('role', 'user')}: {message.get('content', '')}"
        for message in messages[:-1]
    )

    user_message = (
        messages[-1].get("content", "")
        if messages
        else state.get("current_query", "")
    )


    prompt = f"""
        You are an intelligent RAG planner.

        Conversation history:
        {history or "No previous conversation."}

        Latest user message:
        {user_message}

        Determine whether the request can be answered conversationally
        or needs document retrieval.

        If it is a greeting or can be answered from the conversation
        history, output exactly: CONVERSATIONAL

        Otherwise, output a concise search query for retrieving relevant
        documents.

        Output only the decision or search query.
        """

    with logfire.span("Planner Decision"):
        decision = llm.invoke(prompt).content.strip()
        logfire.info(f"Intent identified: {decision}")

    if decision == "CONVERSATIONAL":
        return {
            "current_query": "CONVERSATIONAL", 
            "status": "Handling conversationally (using memory)...", 
            "plan": ["Intent: Conversational/Memory", "Retrieval:Skipped"]
        }

    if decision.upper() == "CONVERSATIONAL":
        return {
            "current_query": "CONVERSATIONAL",
            "status": "Handling conversational request",
            "plan": ["Intent: Conversational", "Retrieval: Skipped"],
        }

    return {
        "current_query": decision,
        "status": f"Retrieval required for: {decision}",
        "plan": [
            "Intent: Technical or knowledge request",
            f"Search query: {decision}",
        ],
    }



