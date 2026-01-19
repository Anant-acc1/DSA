def process_layer(queue, graph, visited, parent):
    temp = []
    for node in queue:
        if node not in visited:
            visited.add(node)
            neighbors = graph[node]
            for neighbor in neighbors:
                if neighbor not in visited and neighbor not in queue:
                    parent[neighbor] = node
                    temp.append(neighbor)
    return temp, visited, parent

def bfs(graph, start):
    queue = [start]
    visited = set()
    layers = []
    parent = {start: None}

    while len(graph) != len(visited):
        layers.append(queue)
        queue, visited, parent = process_layer(queue, graph, visited, parent)

    distances = {}

    for i, layer in enumerate(layers):
        for node in layer:
            distances[node] = i
    return layers, distances, parent

def shortest_path(graph, start, end):
    layers, dist, parent = bfs(graph, start)
    path = []
    current = end
    while current:
        path.append(current)
        current = parent[current]
        if current == start:
            path.append(current)
            break
    return path[::-1]

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E', 'G'],
    'G': ['F']
}
start = 'A'

layers, dist, parent = bfs(graph, start)
for i, layer in enumerate(layers):
    print(f"L{i}: {', '.join(layer)}")
print(f"Distances: {dist}")
print(f"Parent: {parent}")
end = 'C'
path = shortest_path(graph, start, end)
print(f"Shortest path from {start} to {end}: {' -> '.join(path)}")
