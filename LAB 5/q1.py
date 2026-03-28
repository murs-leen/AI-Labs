
def dls(graph, start, goal, limit):

    
    def dfs(node, depth, path, visited):

        
        print(node,end=" ")
        if node == goal:
            return path
        if depth == limit:
            return None

        visited.add(node)

        for neighbour in graph.get(node,[]):
            if neighbour not in visited:
                    result = dfs(neighbour, depth + 1, path + [neighbour],visited)
                    if result is not None:
                        return result
                        
        visited.remove(node)
        return None
    return dfs(start,0,[start],set())

    
def ids(graph, start, goal, max_depth):

    for i in range(max_depth + 1):
        
        print(f"Depth {i}: ", end="")
        result = dls(graph,start,goal,i)
        print('')
        
        if result is not None:
            return result, i
    return None, 0

graph = {
    'P' : ['D','M'],
    'D' : ['A','B'],
    'M' : ['T'],
    'A' : ['L'],
    'L' : ['AI'],
    'B' : ['R'],
    'R' : ['AI'],
    'AI' : [],
    'T' : []
}

path, limit = ids(graph, 'P','AI',5)
if path is not None:
    print(" -> ".join(path))
    print("Depth limit:", limit)
else:
    print("Path not found")
