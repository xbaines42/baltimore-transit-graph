from collections import deque
import heapq
import math


class Graph:

    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    def add_vertex(self, vertex):
        self.adj.setdefault(vertex, [])

    def add_edge(self, source, target, weight=1):
        if weight < 0:
            raise ValueError("Weights must be non-negative")

        self.add_vertex(source)
        self.add_vertex(target)

        self.adj[source].append((target, weight))

        if not self.directed:
            self.adj[target].append((source, weight))

    def bfs(self, start):
        visited = set([start])
        queue = deque([start])
        order = []

        while queue:
            node = queue.popleft()
            order.append(node)

            for neighbor, weight in self.adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    def dfs(self, start):
        visited = set()
        stack = [start]
        order = []

        while stack:
            node = stack.pop()

            if node in visited:
                continue

            visited.add(node)
            order.append(node)

            for neighbor, weight in reversed(self.adj[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

        return order

    def dijkstra(self, start):
        distance = {
            vertex: math.inf
            for vertex in self.adj
        }

        predecessor = {
            vertex: None
            for vertex in self.adj
        }

        distance[start] = 0

        priority_queue = [(0, start)]

        while priority_queue:
            current_distance, node = heapq.heappop(priority_queue)

            if current_distance != distance[node]:
                continue

            for neighbor, weight in self.adj[node]:

                new_distance = current_distance + weight

                if new_distance < distance[neighbor]:

                    distance[neighbor] = new_distance
                    predecessor[neighbor] = node

                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbor)
                    )

        return distance, predecessor
