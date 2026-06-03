import heapq
from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}          # node -> list of (neighbor, weight)
        self.nodes = set()

    def add_node(self, node):
        if node not in self.adj_list:
            self.adj_list[node] = []
            self.nodes.add(node)

    def add_edge(self, u, v, weight, bidirectional=True):
        """Add edge u-v with given weight. If bidirectional, also add v-u."""
        self.add_node(u)
        self.add_node(v)
        self.adj_list[u].append((v, weight))
        if bidirectional:
            self.adj_list[v].append((u, weight))

    def bfs(self, start):
        """Return list of nodes in BFS order."""
        visited = set()
        queue = deque([start])
        visited.add(start)
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor, _ in self.adj_list.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order

    def dfs(self, start, visited=None, order=None):
        """Return list of nodes in DFS order (recursive)."""
        if visited is None:
            visited = set()
            order = []
        visited.add(start)
        order.append(start)
        for neighbor, _ in self.adj_list.get(start, []):
            if neighbor not in visited:
                self.dfs(neighbor, visited, order)
        return order

    def dijkstra(self, source):
        """
        Run Dijkstra from source node.
        Returns (distances, previous) dicts.
        distances[node] = shortest distance from source
        previous[node] = predecessor node on shortest path
        """
        distances = {node: float('inf') for node in self.nodes}
        previous = {node: None for node in self.nodes}
        distances[source] = 0
        min_heap = [(0, source)]   # (distance, node)

        while min_heap:
            current_dist, u = heapq.heappop(min_heap)
            if current_dist > distances[u]:
                continue   # stale entry
            for v, weight in self.adj_list.get(u, []):
                distance = current_dist + weight
                if distance < distances[v]:
                    distances[v] = distance
                    previous[v] = u
                    heapq.heappush(min_heap, (distance, v))

        return distances, previous

    def reconstruct_path(self, previous, destination):
        """Reconstruct path from source to destination using 'previous' dict."""
        path = []
        curr = destination
        while curr is not None:
            path.append(curr)
            curr = previous[curr]
        path.reverse()
        return path

def load_graph_from_json(json_path):
    """Load graph from JSON file containing nodes and edges."""
    import json
    with open(json_path, 'r') as f:
        data = json.load(f)

    graph = Graph()
    for node in data["nodes"]:
        graph.add_node(node)
    for edge in data["edges"]:
        u = edge["from"]
        v = edge["to"]
        w = edge["weight"]
        graph.add_edge(u, v, w, bidirectional=True)
    return graph