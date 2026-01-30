# graph/knowledge_graph.py
import networkx as nx

class KnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_event(self, event, tags):
        host = event["host"]
        user = event["user"]
        proc = event["process"]

        self.graph.add_node(host, type="host")
        self.graph.add_node(user, type="user")
        self.graph.add_node(proc, type="process")

        self.graph.add_edge(user, host, relation="logged_in")
        self.graph.add_edge(host, proc, relation="spawned")

        for tag in tags:
            self.graph.add_node(tag, type="ttp")
            self.graph.add_edge(proc, tag, relation="matches")

    def query_neighbors(self, node):
        return list(self.graph.neighbors(node))