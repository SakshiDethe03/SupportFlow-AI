from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from app.state import SupportState

from app.agents.supervisor import supervisor
from app.agents.responder import responder
from app.agents.multi_router import multi_router

builder = StateGraph(SupportState)

builder.add_node("supervisor", supervisor)
builder.add_node("multi_router", multi_router)
builder.add_node("response", responder)

builder.add_edge(START, "supervisor")
builder.add_edge("supervisor", "multi_router")
builder.add_edge("multi_router", "response")
builder.add_edge("response", END)

graph = builder.compile(checkpointer=MemorySaver())
