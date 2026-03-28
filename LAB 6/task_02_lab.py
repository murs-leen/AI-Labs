import heapq
import networkx as nx
import matplotlib.pyplot as plt

def A_Star(graph, start, goal, heuristic):

    openList = []
    heapq.heappush(openList, (heuristic[start], start))
    parent = {}
    closedSet = set()

    g_costs = {start: 0}

    while openList:
        _, current = heapq.heappop(openList)
        
        if current == goal:
            return constructPath(start, goal, parent)
            
        if current in closedSet:
            continue
            
        closedSet.add(current)
        
        for neighbor, cost in graph.get(current, {}).items():
            if neighbor in closedSet:
                continue
                
            # Calculate the new actual cost (g)
            tentative_g = g_costs[current] + cost
            
            # If we found a shorter path to the neighbor, or it's a new neighbor
            if neighbor not in g_costs or tentative_g < g_costs[neighbor]:
                parent[neighbor] = current
                g_costs[neighbor] = tentative_g
                
                # f(n) = g(n) + h(n)
                f_cost = tentative_g + heuristic[neighbor]
                heapq.heappush(openList, (f_cost, neighbor))
                
    return None

def constructPath(start, goal, parent):
    path = [goal]
    while goal != start:
        goal = parent[goal]
        path.append(goal)
    path.reverse()
    return path

coordinates = {
    'A': (0, 2),
    'B': (2, 4),
    'C': (2, 0),
    'D': (4, 4),
    'E': (6, 4),
    'F': (8, 2)
}

def manhattan_distance(node1, node2):
    x1, y1 = coordinates[node1]
    x2, y2 = coordinates[node2]
    return abs(x1 - x2) + abs(y1 - y2)

heuristic = {node: manhattan_distance(node, 'F') for node in coordinates}


graph = {
    'A': {'B': 3, 'C': 3, 'D': 5, 'E': 4, 'F': 0},
    'B': {},
    'C': {},
    'D': {},
    'E': {},
    'F': {}
}

print("Heuristic Values:", heuristic)
optimal_path = A_Star(graph, 'A', 'F', heuristic)
print("Complete Optimal Path:", optimal_path)

# Plotting Graph

G = nx.DiGraph()
for node, neighbors in graph.items():
    for neighbor, cost in neighbors.items():
        G.add_edge(node, neighbor, weight=cost)

pos = coordinates 

# Draw the base graph
nx.draw(G, pos, with_labels=True, node_size=2000, node_color='skyblue', font_size=10, font_weight='bold', arrows=True)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

if optimal_path:
    path_edges = [(optimal_path[i], optimal_path[i+1]) for i in range(len(optimal_path)-1)]
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='green', width=3)
    nx.draw_networkx_nodes(G, pos, nodelist=optimal_path, node_color='lightgreen', node_size=2000)

plt.title('A* Network Routing Graph')
plt.show()