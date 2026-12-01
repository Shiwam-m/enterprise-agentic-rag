# HSILGNE

import os 
import logfire 
from dotenv import load_dotenv

from fastapi import FastAPI, Response 
from app.agents.graph import rag_agent 

from pydantic import BaseModel 
from typing import Optional 

# from fastapi import HTTPException





# ******************
from fastapi import FastAPI, Response, HTTPException                                                                                                       
from fastapi.middleware.cors import CORSMiddleware   
# ******************



load_dotenv()
logfire.configure(token=os.getenv("LOGFIRE_TOKEN"))


app = FastAPI(title="Enterprise Agentic RAG API")



# ******************
# Enable CORS for frontend widget communication                                                                                                            
app.add_middleware(                                                                                                                                        
    CORSMiddleware,                                                                                                                                        
    allow_origins=["*"],  # Allows requests from any origin during development                                                                             
    allow_credentials=True,
    allow_methods=["*"],  # Allows GET, POST, OPTIONS, etc.                                                                                                
    allow_headers=["*"],  # Allows all headers (Content-Type, Authorization, etc.)                                                                         
)     
# ******************








class QueryRequest(BaseModel):
    q: str 
    thread_id: Optional[str] = "default_user"


@app.get("/")
def home():
    return {
        "message":"Enterprise LangGrpah RAG API is live."
    }


@app.get("/graph")
def get_graph_image():
    """
    Returns the Mermaid image of the agent's workflow.
    """
    try: 
        png_bytes = rag_agent.get_graph().draw_mermaid_png()
        return Response(content=png_bytes, media_type="image/png")
    except Exception as e:
        return {"error": f"Could not generate graph image: {e}"}


@app.post("/query")
def query(request: QueryRequest):
    """
    Executes the LangGraph RAG flow with memory using POST requests.    
    """

    q = request.q
    thread_id = request.thread_id
    initial_state = {
        "messages": [{"role": "user", "content": q}],
        "current_query": q, 
        "documents": [], 
        "Plan": ["Start"], 
        "status": "Initializing Graph..."
    }

    # Configurable for memory (Thread_ID)
    config = {"configurable": {"thread_id": thread_id}}

    try:
        final_output = rag_agent.invoke(initial_state, config=config)

        return {
            "question": q, 
            "answer": final_output.get("final_answer"), 
            "thought_process": final_output.get("Plan"), 
            "status": final_output.get("status"), 
            "source": final_output.get("documents", [])
        }
    # except Exception as e:
    #     logfire.error(f"Backend Execution Failed: {e}")
    #     return {
    #         "question": q, 
    #         "answer": "I apologize, but I encountered an internal error while process.",
    #         "thought_process": ["Error encountered during Execution."], 
    #         "status": "error", 
    #         "source": []
    #     }

    except Exception:
        logfire.exception("Backend execution failed")
        raise HTTPException(
            status_code=500,
            detail="RAG workflow failed. Inspect the server traceback.",
        )