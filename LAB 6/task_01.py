import heapq
import networkx as nx
import matplotlib.pyplot as plt

def GBFS(graph, start, goal, heuristic):

    openList=[]
    heapq.heappush(openList,(heuristic[start],start))
    parent={}
    closedSet=set()

    while openList:

        _,current = heapq.heappop(openList)
        if current == goal:
            return constructPath(start,goal,parent)
        
        if current in closedSet:
            continue

        closedSet.add(current)

        for neighbor in graph.get(current,[]):

            if neighbor not in closedSet:
                parent[neighbor]=current
                heapq.heappush(openList,(heuristic[neighbor],neighbor))
    return None


def constructPath(start,goal,parent):

    path=[goal]

    while goal != start:
        goal=parent[goal]
        path.append(goal)
    path.reverse()

    return path


graph={
    'A':['B','C'],
    'B':['D'],
    'C':['D'],
    'D':['E'],
    'E':[]
}

heuristic={
    'A':4,
    'B':2,
    'C':1,
    'D':1,
    'E':0
}

print(GBFS(graph,'A','E',heuristic))

G=nx.Graph()
for node, neighbor in graph.items():
    for neighbor in neighbor:
        G.add_edge(node, neighbor)

pos=nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color='skyblue', font_size=7, font_weight='bold')
plt.title('Task Scheduling graph')
plt.show()