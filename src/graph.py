import json


class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, source, destination, weight):
        if source not in self.graph:
            self.graph[source] = []

        if destination not in self.graph:
            self.graph[destination] = []

        self.graph[source].append((destination, weight))
        self.graph[destination].append((source, weight))

    def load_from_json(self, file_path):
        with open(file_path, "r") as file:
            data = json.load(file)

        for source in data:
            for destination, weight in data[source].items():

                edge_exists = any(
                    neighbor == destination
                    for neighbor, _ in self.graph.get(source, [])
                )

                if not edge_exists:
                    self.add_edge(source, destination, weight)

        return self.graph