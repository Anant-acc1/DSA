def process_layer(queue, graph, visited):
    if not queue:
        return [], visited
    temp = []
    for node in queue:
        if node not in visited:
            visited.add(node)
            neighbors = graph[node]
            for neighbor in neighbors:
                if neighbor not in visited and neighbor not in queue:
                    temp.append(neighbor)
    return temp, visited


def bfs(graph, start):
    queue = [start]
    visited = set()
    layers = []

    while queue:
        layers.append(queue)  # Append a copy of current layer
        queue, visited = process_layer(queue, graph, visited)

    distances = {}

    for i, layer in enumerate(layers):
        for node in layer:
            distances[node] = i
    return layers, distances


def shortest_path(graph, start, end):
    queue = [start]
    visited = {start}
    parent = {start: None}

    while queue:
        temp = []
        for node in queue:
            if node == end:
                path = []
                current = end
                while current is not None:
                    path.append(current)
                    current = parent[current]
                return path[::-1]

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = node
                    temp.append(neighbor)
        queue = temp

    return []

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
start = 'A'

layers, dist = bfs(graph, start)
for i, layer in enumerate(layers):
    print(f"L{i}: {', '.join(layer)}")
print(f"Distances: {dist}")
end = 'F'
path = shortest_path(graph, start, end)
print(f"Shortest path from {start} to {end}: {' -> '.join(path)}")
print("Time complexity: O(E + V), space: O(V)")