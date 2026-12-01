from langgraph.graph import StateGraph, END, START
from langgraph.checkpoint.memory import MemorySaver

from app.agents.state import AgentState
from app.agents.nodes.planner import planner_node
from app.agents.nodes.retriever import retriever_node
from app.agents.nodes.responder import generate_node


# Initialize the state graph
workflow = StateGraph(AgentState)

# Register nodes
workflow.add_node("planner", planner_node)
workflow.add_node("retriever", retriever_node)
workflow.add_node("responder", generate_node)

workflow.add_edge(START, "planner")

# Route based on the planner's decision
def route_planner(state: AgentState):
    if state["current_query"] == "CONVERSATIONAL":
        return "responder"
    return "retriever"


# Define workflow edges
workflow.set_entry_point("planner")

workflow.add_conditional_edges(
    "planner",
    route_planner,
    {
        "retriever": "retriever",
        "responder": "responder",
    },
)

workflow.add_edge("retriever", "responder")
workflow.add_edge("responder", END)


# Compile graph with memory
checkpointer = MemorySaver()
rag_agent = workflow.compile(checkpointer=checkpointer)
