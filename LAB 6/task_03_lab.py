import heapq

heuristics = {
    'S': 10, 'A': 9, 'B': 7, 'C': 8, 'D': 6, 
    'E': 4, 'F': 7, 'G': 0, 'H': 3, 'I': 10
}

# Undirected Graph with weights g(n)
edges = [
    ('S', 'A', 2), ('S', 'B', 4),
    ('A', 'B', 2), ('A', 'C', 2), ('A', 'D', 7), ('A', 'G', 15),
    ('B', 'D', 1), ('B', 'E', 5),
    ('C', 'F', 2), ('C', 'I', 6),
    ('D', 'F', 2), ('D', 'H', 3),
    ('E', 'H', 1),
    ('F', 'G', 7),
    ('H', 'G', 3),
    ('I', 'G', 10)
]

# Build the adjacency list dictionary
graph = {node: {} for node in heuristics}
for u, v, cost in edges:
    graph[u][v] = cost
    graph[v][u] = cost  # undirected

start_node = 'S'
goal_node = 'G'


def bfs(start, goal):
    """Breadth-First Search: Uses a Queue."""
    queue = [(start, [start])]
    visited = set([start])
    
    while queue:
        curr, path = queue.pop(0)
        
        if curr == goal:
            return path
            
        # Standard alphabetical expansion
        for neighbor in sorted(graph[curr].keys()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None


def dfs(start, goal):
    """Depth-First Search: Uses a Stack."""
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        curr, path = stack.pop()
        
        if curr == goal:
            return path
            
        if curr not in visited:
            visited.add(curr)
            # Push in reverse alphabetical so smallest is popped first
            for neighbor in sorted(graph[curr].keys(), reverse=True):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    return None


def dls(start, goal, limit):
    "Depth-Limited Search: Uses recursion with a Limited depth."
    def recursive_dls(curr, path, depth):
        if curr == goal:
            return path
        if depth == limit:
            return "CUTOFF"
            
        cutoff_occurred = False
        # Alphabetical expansion
        for neighbor in sorted(graph[curr].keys()):
            if neighbor not in path:  # Prevent cycles
                result = recursive_dls(neighbor, path + [neighbor], depth + 1)
                if result == "CUTOFF":
                    cutoff_occurred = True
                elif result is not None:
                    return result
        return "CUTOFF" if cutoff_occurred else None

    return recursive_dls(start, [start], 0)

def ids(start, goal, max_depth):
    """Iterative Deepening Search: Loops DLS up to max_depth."""
    for depth in range(max_depth + 1):
        result = dls(start, goal, depth)
        if result != "CUTOFF" and result is not None:
            return result
    return None

def ucs(start, goal):
    
    """Uniform Cost Search: Cost-sensitive using g(n)."""
    # Priority Queue elements: (cumulative_cost, node, path)
    pq = [(0, start, [start])]
    visited = set()
    
    while pq:
        cost, curr, path = heapq.heappop(pq)
        
        if curr == goal:
            return path
            
        if curr in visited:
            continue
            
        visited.add(curr)
        
        # Alphabetical expansion natively handled by heapq tie-breaking on 'node' string
        for neighbor in sorted(graph[curr].keys()):
            if neighbor not in visited:
                new_cost = cost + graph[curr][neighbor]
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))
    return None

def bidirectional_bfs(start, goal):
    """Bidirectional BFS: Searches from both S and G simultaneously."""
    q_start = [(start, [start])]
    q_goal = [(goal, [goal])]
    
    visited_start = {start: [start]}
    visited_goal = {goal: [goal]}
    
    while q_start and q_goal:
        # 1. Expand from Start side
        curr_s, path_s = q_start.pop(0)
        for neighbor in sorted(graph[curr_s].keys()):
            if neighbor not in visited_start:
                new_path = path_s + [neighbor]
                visited_start[neighbor] = new_path
                q_start.append((neighbor, new_path))
                
                # Check intersection
                if neighbor in visited_goal:
                    return new_path + visited_goal[neighbor][::-1][1:]

        # 2. Expand from Goal side
        curr_g, path_g = q_goal.pop(0)
        for neighbor in sorted(graph[curr_g].keys()):
            if neighbor not in visited_goal:
                new_path = path_g + [neighbor]
                visited_goal[neighbor] = new_path
                q_goal.append((neighbor, new_path))
                
                # Check intersection
                if neighbor in visited_start:
                    return visited_start[neighbor] + new_path[::-1][1:]
    return None

# =========================
# PART B: INFORMED SEARCHES
# ==========================

def greedy_bfs(start, goal):
    """Greedy Best-First Search: Uses ONLY h(n)."""
    # pq elements: (heuristic_value, node, path)
    pq = [(heuristics[start], start, [start])]
    visited = set()
    
    while pq:
        h, curr, path = heapq.heappop(pq)
        
        if curr == goal:
            return path
            
        if curr in visited:
            continue
            
        visited.add(curr)
        
        for neighbor in sorted(graph[curr].keys()):
            if neighbor not in visited:
                heapq.heappush(pq, (heuristics[neighbor], neighbor, path + [neighbor]))
    return None

def a_star(start, goal):
    """A* Search: Uses f(n) = g(n) + h(n)."""
    # pq elements: (f_score, node, g_score, path)
    pq = [(heuristics[start], start, 0, [start])]
    # Track minimum g-cost to a node to allow better paths to override
    visited_costs = {} 
    
    while pq:
        f, curr, g, path = heapq.heappop(pq)
        
        if curr == goal:
            return path
            
        # If we have found a shorter path to this node before, skip it
        if curr in visited_costs and visited_costs[curr] <= g:
            continue
            
        visited_costs[curr] = g
        
        for neighbor in sorted(graph[curr].keys()):
            edge_cost = graph[curr][neighbor]
            new_g = g + edge_cost
            new_f = new_g + heuristics[neighbor]
            
            if neighbor not in visited_costs or new_g < visited_costs[neighbor]:
                heapq.heappush(pq, (new_f, neighbor, new_g, path + [neighbor]))
    return None

def rbfs(start, goal):
    """Recursive Best-First Search: Uses f(n) = g(n) + h(n) with an f-limit."""
    class RBFSNode:
        def __init__(self, name, g, parent_path):
            self.name = name
            self.g = g
            self.f = g + heuristics[name]
            self.path = parent_path + [name]

    def rbfs_recursive(node, f_limit):
        if node.name == goal:
            return node.path, node.f

        successors = []
        for neighbor in sorted(graph[node.name].keys()):
            if neighbor not in node.path:  # Basic loop avoidance
                cost = graph[node.name][neighbor]
                successors.append(RBFSNode(neighbor, node.g + cost, node.path))

        if not successors:
            return None, float('inf')

        # Inherit f-value from parent if it's higher
        for s in successors:
            s.f = max(s.f, node.f)

        while True:
            # Sort by f-value, tie-break alphabetically (by name)
            successors.sort(key=lambda x: (x.f, x.name))
            best = successors[0]

            if best.f > f_limit:
                return None, best.f

            # Find the second best f-value (or infinity if only 1 child)
            alternative_f = successors[1].f if len(successors) > 1 else float('inf')
            
            # Recursive call bounding to the minimum of current limit or alternative
            result, best.f = rbfs_recursive(best, min(f_limit, alternative_f))

            if result is not None:
                return result, best.f

    initial_node = RBFSNode(start, 0, [])
    result, _ = rbfs_recursive(initial_node, float('inf'))
    return result

if __name__ == "__main__":
    print("-" * 50)
    print("PART A: UNINFORMED SEARCHES")
    print("-" * 50)
    print(f"1. BFS Path:             {bfs(start_node, goal_node)}")
    print(f"2. DFS Path:             {dfs(start_node, goal_node)}")
    print(f"3. DLS (limit=4) Path:   {dls(start_node, goal_node, limit=4)}")
    print(f"4. IDS (max depth=4):    {ids(start_node, goal_node, max_depth=4)}")
    print(f"5. UCS Path:             {ucs(start_node, goal_node)}")
    print(f"6. Bidirectional BFS:    {bidirectional_bfs(start_node, goal_node)}")
    
    print("\n" + "-" * 50)
    print("PART B: INFORMED SEARCHES")
    print("-" * 50)
    print(f"7. Greedy BFS Path:      {greedy_bfs(start_node, goal_node)}")
    print(f"8. A* Search Path:       {a_star(start_node, goal_node)}")
    print(f"9. RBFS Path:            {rbfs(start_node, goal_node)}")
    print("-" * 50)