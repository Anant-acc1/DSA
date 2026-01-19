def dfs(graph, start, visited):

    for adjacent in graph[start]:
        if adjacent not in visited:
            visited[adjacent] = start
            dfs(graph, adjacent, visited)

def find_path(graph, start, end):
    parent = {start: None}
    dfs(graph, start, parent)
    current = parent[end]
    path = [end]
    while current:
        path.append(current)
        current = parent[current]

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
end = 'C'

parent = {start: None}
dfs(graph, start, parent)
print(parent)
path = find_path(graph, start, end)
print(f"Path from {start} to {end}: {' -> '.join(path)}")
