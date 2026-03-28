from collections import deque

def bidirectional_bfs(graph, start, goal, trace=False):

    if start == goal:
        return [start], 0

    q1 = deque([start])   # forward queue
    q2 = deque([goal])    # backward queue

    visited1 = {start}
    visited2 = {goal}

    parent1 = {start: None}
    parent2 = {goal: None}

    meet = None

    while q1 and q2:

        # ---- forward side ----
        size = len(q1)

        if trace:
            print("Forward:", list(q1))

        for _ in range(size):
            node = q1.popleft()

            for nei in graph[node]:
                if nei not in visited1:
                    visited1.add(nei)
                    parent1[nei] = node
                    q1.append(nei)

                    if nei in visited2:
                        meet = nei
                        break
            if meet:
                break

        if meet:
            break

        # ---- backward side ----
        size = len(q2)

        if trace:
            print("Backward:", list(q2))

        for _ in range(size):
            node = q2.popleft()

            for nei in graph[node]:
                if nei not in visited2:
                    visited2.add(nei)
                    parent2[nei] = node
                    q2.append(nei)

                    if nei in visited1:
                        meet = nei
                        break
            if meet:
                break

        if meet:
            break

    if not meet:
        return None, 0

    if trace:
        print("Met at:", meet)

    # build path from start to meet
    path1 = []
    node = meet
    while node:
        path1.append(node)
        node = parent1[node]
    path1.reverse()

    path2 = []
    node = parent2[meet]
    while node:
        path2.append(node)
        node = parent2[node]

    final_path = path1 + path2
    return final_path, len(final_path) - 1


graph = {
    'S': ['A', 'B'],
    'A': ['S', 'C', 'D'],
    'B': ['S', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['A', 'B', 'F', 'G'],
    'E': ['B', 'G'],
    'F': ['C', 'D', 'H'],
    'G': ['D', 'E', 'H'],
    'H': ['F', 'G', 'T'],
    'T': ['H']
}

path, hops = bidirectional_bfs(graph, "S", "T", trace=True)

if path:
    print("\nFinal Path:", " -> ".join(path))
    print("Number of hops:", hops)
else:
    print("Path not found")
