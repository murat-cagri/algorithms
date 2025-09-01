graph = dict()
graph['A'] = {'B': 5, 'D': 9, 'E': 2}
graph['B'] = {'A': 5, 'C': 2}
graph['C'] = {'B': 2, 'D': 3}
graph['D'] = {'A': 9, 'F': 2, 'C': 3}
graph['E'] = {'A': 2, 'F': 3}
graph['F'] = {'E': 3, 'D': 2}

table = {
    'A': [0, None],
    'B': [float("inf"), None],
    'C': [float("inf"), None],
    'D': [float("inf"), None],
    'E': [float("inf"), None],
    'F': [float("inf"), None],
}

DISTANCE = 0
PREVIOUS_NODE = 1

def get_shortest_distance(table, vertex):
    return table[vertex][DISTANCE]

def get_distance(graph, first_node, second_node):
    return graph[first_node][second_node]

def set_shortest_distance(table, vertex, new_distance):
    table[vertex][DISTANCE] = new_distance

def set_previous_node(table, vertex, previous_node):
    table[vertex][PREVIOUS_NODE] = previous_node

def get_next_node(table, visited_nodes):
    unvisited_nodes = list(set(table.keys()).difference(visited_nodes))
    assumed_min = table[unvisited_nodes[0]][DISTANCE]
    next_node = unvisited_nodes[0]
    for vertex in unvisited_nodes:
        if assumed_min > table[vertex][DISTANCE]:
            next_node = vertex
            assumed_min = table[vertex][DISTANCE]
    return next_node

def find_shortest_path(table, graph, origin):
    visited_nodes = []
    current_node = origin
    while True:
        adjacent_nodes = graph[current_node]
        if set(adjacent_nodes.keys()).issubset(set(visited_nodes)):
            pass
        else:
            unvisited_nodes = set(adjacent_nodes.keys()).difference(set(visited_nodes))
            for vertex in unvisited_nodes:
                total_distance = get_shortest_distance(table, current_node) + get_distance(graph, current_node, vertex)

                if total_distance < get_shortest_distance(table, vertex):
                    set_shortest_distance(table, vertex, total_distance)
                    set_previous_node(table, vertex, current_node)

        visited_nodes.append(current_node)

        if len(visited_nodes) == len(graph.keys()):
            break

        current_node = get_next_node(table, visited_nodes)

    return table

shortest_distance_table = find_shortest_path(table, graph, 'A')
for k in sorted(shortest_distance_table):
    print("{} - {}".format(k,shortest_distance_table[k]))