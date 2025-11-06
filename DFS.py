graph1 = {'5': ['3', '7'], '3': ['2', '4'], '7': ['8'], '2': [], '4': ['8'], '8': []}

visited = []
stack = []

def dfs(visited, graph, node):
    stack.append(node)

    while stack:
        m = stack.pop()
        if m not in visited:
            print(m, end = ", ")
            visited.append(m)

            for neighbour in reversed(graph[m]):
                if neighbour not in visited:
                    stack.append(neighbour)

print("DFS Data for the graph is: ")
dfs(visited, graph1, "5")