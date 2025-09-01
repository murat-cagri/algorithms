from graph import edges_list

graph = dict()
graph['A'] = {'B': 5, 'D': 9, 'E': 2}
graph['B'] = {'A': 5, 'C': 2}
graph['C'] = {'B': 2, 'D': 3}
graph['D'] = {'A': 9, 'F': 2, 'C': 3}
graph['E'] = {'A': 2, 'F': 3}
graph['F'] = {'E': 3, 'D': 2}

class KruskalMST:
    def __init__(self):
        self.parent = {}

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u != root_v:
            self.parent[root_v] = root_u

    def create_edges(self, graph):
        edges_list = []
        seen = set()
        for vertex in graph.keys():
            for neighbour in graph[vertex]:
                if (neighbour, vertex) not in seen:
                    edges_list.append([(vertex, neighbour), graph[vertex][neighbour]])
                    seen.add((vertex, neighbour))
        return edges_list

    def mst(self, graph):
        for key in graph.keys():
            self.parent[key] = key

        edges_list = sorted(self.create_edges(graph), key=lambda x: x[1])
        sum = 0
        count = 0
        for edge in edges_list:
            (u, v), weight = edge
            if self.find(u) != self.find(v):
                self.union(u, v)
                sum = sum + weight
                count = count + 1
                if count == len(graph.keys()) - 1:
                    break
        return sum


mst = KruskalMST()
print(mst.mst(graph))