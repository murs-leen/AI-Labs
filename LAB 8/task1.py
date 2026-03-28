import math

tree = {
    'S': {'type': 'MAX', 'children': ['A', 'B']},
    'A': {'type': 'MIN', 'children': ['C', 'D']},
    'B': {'type': 'MIN', 'children': ['E', 'F']},
    'C': {'type': 'MAX', 'children': [3, 12]},
    'D': {'type': 'MAX', 'children': [12, 8]},
    'E': {'type': 'MAX', 'children': [8, 4]},
    'F': {'type': 'MAX', 'children': [6, 0]}
}

def minimax(node_name):
    
    # Base Case: If it's a leaf node , return it

    if type(node_name) is int:
        return node_name, [str(node_name)]

    node = tree[node_name]
    is_max = node['type'] == 'MAX'

    # Set initial worst-case values

    best_val = -math.inf if is_max else math.inf
    best_path = []

    for child in node['children']:
        val, path = minimax(child)
        
        # If it's the MAX player
        if is_max:
            if val > best_val:
                best_val = val
                best_path = [node_name] + path

        # If it's the MIN player
        else:
            if val < best_val:
                best_val = val
                best_path = [node_name] + path

    return best_val, best_path

if __name__ == "__main__":
    mm_val, mm_path = minimax('S')
    
    print(f"Optimal Value     : {mm_val}")
    print(f"Best Path         : {' -> '.join(mm_path)}")
    print(f"Time Complexity   : O(b^m) -> where b=2 (branching factor), m=3 (depth)")
    print(f"Space Complexity  : O(b * m) or O(m) -> depends on depth of the tree (3)")