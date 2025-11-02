def convert_edge_to_adjacency(vertices: list, edges: list) -> dict:
    """
    A function to convert edge list graphs to adjacency list graphs
    Args: vertices: list of vertices in the graph
          edges: list of edges in the graph (as pairs of vertices)
    Returns: A dictionary with keys as "from" and values as "to"
    """
    graph = {}
    for v in vertices:
        graph[v] = []

    for edge in edges:
        graph[edge[0]].append(edge[1])
        graph[edge[1]].append(edge[0])

    return graph

# Test case to see if the conversion is working properly.
'''
v = ["u", "v", "w", "z"]
e = [["u", "v"], ["v", "w"], ["u", "w"], ["z", "w"]]

graph = convert_edge_to_adjacency(v, e)

for v in graph:
    print(f"{v}: {graph[v]}")
'''