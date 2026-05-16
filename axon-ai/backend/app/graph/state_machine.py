from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional
from app.agents.outreach import send_outreach_email
import logging

logger = logging.getLogger(__name__)

class AgentState(TypedDict):
    lead_id: str
    current_stage: str
    score: int
    retries: int

def outreach_node(state: AgentState):
    logger.info(f"Running outreach node for {state['lead_id']}")
    res = send_outreach_email(state['lead_id'])
    if res.get("status") == "success":
        state["current_stage"] = "contacted"
    else:
        state["retries"] += 1
    return state

def qualify_node(state: AgentState):
    logger.info(f"Running qualify node for {state['lead_id']}")
    # Qualification logic is primarily handled by the check_replies celery task,
    # but this node represents the state transition after a score is updated.
    return state

def route_lead(state: AgentState) -> str:
    if state["score"] >= 7:
        return "book_call"
    elif state["score"] < 4:
        return "cold"
    else:
        return "nurture"

# Define Graph
workflow = StateGraph(AgentState)

workflow.add_node("outreach", outreach_node)
workflow.add_node("qualify", qualify_node)
# Empty nodes for routing destinations
workflow.add_node("book_call", lambda x: x)
workflow.add_node("nurture", lambda x: x)
workflow.add_node("cold", lambda x: x)

workflow.set_entry_point("outreach")
workflow.add_edge("outreach", "qualify")

# Conditional routing from qualify
workflow.add_conditional_edges(
    "qualify",
    route_lead,
    {
        "book_call": "book_call",
        "nurture": "nurture",
        "cold": "cold"
    }
)

workflow.add_edge("book_call", END)
workflow.add_edge("nurture", END)
workflow.add_edge("cold", END)

app_graph = workflow.compile()
