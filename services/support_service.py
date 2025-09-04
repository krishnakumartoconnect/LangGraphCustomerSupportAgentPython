from core.graph_builder import SupportGraphBuilder
from models.state import State

class SupportService:
    def __init__(self):
        builder = SupportGraphBuilder()
        self.app_graph = builder.build()

    def run_query(self, query: str) -> State:
        return self.app_graph.invoke({"query": query})
