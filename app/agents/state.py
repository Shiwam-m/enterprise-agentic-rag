from typing import TypedDict, List, Annotated 
import operator 


class AgentState(TypedDict):
    """
    Using Annotated with operator.add ensure that msg are appended to the history rather then replaced.
    """
    messges: Annotated[List[dict], operator.add]
    current_query: str 
    documents: List[str]
    plan: List[str]
    status: List[str]
    final_answer: str

