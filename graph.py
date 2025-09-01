# Adjacency Matrix
from collections import deque

graph = dict()
graph['A'] = ['B', 'G', 'D']
graph['B'] = ['A', 'F', 'E']
graph['C'] = ['F', 'H']
graph['D'] = ['F', 'A']
graph['E'] = ['B', 'G']
graph['F'] = ['B', 'D', 'C']
graph['G'] = ['A', 'E']
graph['H'] = ['C']

matrix_elements = sorted(graph.keys())
cols = rows = len(matrix_elements)

adjacency_matrix = [[0 for x in range(rows)] for y in range(cols)]
edges_list = []

for key in graph:
    for neighbour in graph[key]:
        edges_list.append((key, neighbour))

print(edges_list)

for edge in edges_list:
    key_index = matrix_elements.index(edge[0])
    neighbour_index = matrix_elements.index(edge[1])
    adjacency_matrix[key_index][neighbour_index] = 1

[print(item) for item in adjacency_matrix]

def breadth_first_search(graph, source):
    visited_nodes = [source]
    dq = deque([source])
    while dq:
        elm = dq.popleft()
        adjacent_nodes = sorted(list(set(graph[elm]).difference(set(visited_nodes))))
        if len(adjacent_nodes) > 0:
            for node in adjacent_nodes:
                visited_nodes.append(node)
                dq.append(node)
    return visited_nodes

def depth_first_search(graph, source):
    graph_stack = [source]
    visited_nodes = []

    node = source
    while graph_stack:
        if node not in visited_nodes:
            visited_nodes.append(node)

        adjacent_nodes = sorted(list(set(graph[node]).difference(set(visited_nodes))))

        if set(adjacent_nodes).issubset(set(visited_nodes)):
            graph_stack.pop()
            if graph_stack:
                node = graph_stack[-1]
            continue
        else:
            next_node = adjacent_nodes[0]
            graph_stack.append(next_node)
            node = next_node

    return visited_nodes




print(breadth_first_search(graph, 'A') == ['A', 'B', 'D', 'G', 'E', 'F', 'C', 'H'])

graph = dict()
graph['A'] = ['B', 'S']
graph['B'] = ['A']
graph['S'] = ['A','G','C']
graph['D'] = ['C']
graph['G'] = ['S','F','H']
graph['H'] = ['G','E']
graph['E'] = ['C','H']
graph['F'] = ['C','G']
graph['C'] = ['D','S','E','F']

print(depth_first_search(graph, 'A'))


