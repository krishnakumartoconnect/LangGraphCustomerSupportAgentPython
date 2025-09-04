from langgraph.graph import StateGraph, END
from services.handlers import SupportHandlers
from models.state import State

class SupportGraphBuilder:
    def __init__(self):
        self.workflow = StateGraph(State)

    def build(self):
        self.workflow.add_node("categorize", SupportHandlers.categorize)
        self.workflow.add_node("analyze_sentiment", SupportHandlers.analyze_sentiment)
        self.workflow.add_node("handle_technical", SupportHandlers.handle_technical)
        self.workflow.add_node("handle_billing", SupportHandlers.handle_billing)
        self.workflow.add_node("handle_general", SupportHandlers.handle_general)
        self.workflow.add_node("escalate", SupportHandlers.escalate)

        self.workflow.add_edge("categorize", "analyze_sentiment")

        self.workflow.add_conditional_edges(
            "analyze_sentiment",
            SupportHandlers.route_query,
            {
                "handle_technical": "handle_technical",
                "handle_billing": "handle_billing",
                "handle_general": "handle_general",
                "escalate": "escalate"
            }
        )

        # Endpoints
        self.workflow.add_edge("handle_technical", END)
        self.workflow.add_edge("handle_billing", END)
        self.workflow.add_edge("handle_general", END)
        self.workflow.add_edge("escalate", END)

        self.workflow.set_entry_point("categorize")
        return self.workflow.compile()
