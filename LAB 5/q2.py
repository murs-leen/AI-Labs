import heapq

def ucs(graph, start, goal):

    pq = []
    heapq.heappush(pq, (0, start, [start]))

    expanded = set()

    while pq:

        cost, node, path = heapq.heappop(pq)

        if node == goal:
            return cost, path

        if node in expanded:
            continue

        expanded.add(node)

        # check all neighbours
        for neighbour, weight in graph[node]:
            if neighbour not in expanded:
                new_cost = cost + weight
                new_path = path + [neighbour]
                heapq.heappush(pq, (new_cost, neighbour, new_path))

    return None, None


graph = {
    'S': [('A',2), ('B',5)],
    'A': [('S',2), ('B',1), ('C',2), ('D',4)],
    'B': [('S',5), ('A',1), ('D',1), ('E',7)],
    'C': [('A',2), ('D',1), ('F',3)],
    'D': [('A',4), ('B',1), ('C',1), ('F',5), ('G',2)],
    'E': [('B',7), ('G',1)],
    'F': [('C',3), ('D',5), ('G',2)],
    'G': [('D',2), ('E',1), ('F',2)]
}

cost, path = ucs(graph, 'S', 'G')

if path:
    print("Least cost path:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found")
