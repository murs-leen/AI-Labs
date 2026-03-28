import math

tree = {
    'S': ['MAX', ['A', 'B']],
    'A': ['MIN', ['C', 'D']],
    'B': ['MIN', ['E', 'F']],
    'C': ['MAX', [3, 12]],
    'D': ['MAX', [12, 8]],
    'E': ['MAX', [8, 4]],
    'F': ['MAX', [6, 0]]
}

pruned_nodes = []

def alphabeta(node_name, alpha, beta):
    if type(node_name) is int:
        return node_name, [str(node_name)] 

    node_type, branches = tree[node_name]
    is_max = node_type == 'MAX'

    best_val = None
    best_path = []

    for child in branches:
        val, path = alphabeta(child, alpha, beta)

        # Agar best_val abhi tak khali (None) hai, tou pehli value ko hi best maan lo
        if best_val is None:
            best_val = val
            best_path = [node_name] + path
        elif is_max:
            if val > best_val:
                best_val = val
                best_path = [node_name] + path
        else:
            if val < best_val:
                best_val = val
                best_path = [node_name] + path

        # Alpha aur Beta ki values ko update karna
        if is_max:
            alpha = max(alpha, best_val)
        else:
            beta = min(beta, best_val)

        # PRUNING CONDITION:
        if beta <= alpha:
            # Figure out which remaining children are being skipped/pruned
            idx = branches.index(child)
            pruned = branches[idx+1:]
            pruned_nodes.extend(pruned)
            break # Stop evaluating further branches!

    return best_val, best_path

if __name__ == "__main__":
    ab_val, ab_path = alphabeta('S', -math.inf, math.inf)
    
    # Format the pruned nodes slightly to show what got cut off
    formatted_pruned = []
    for p in pruned_nodes:
        if type(p) is int:
            formatted_pruned.append(f"Leaf Node '{p}'")
        else:
            formatted_pruned.append(f"Branch '{p}' (and all its children)")

    print(f"Optimal Value     : {ab_val}")
    print(f"Best Path         : {' -> '.join(ab_path)}")
    print(f"Pruned Nodes      : {', '.join(formatted_pruned)}")
    print(f"Time Complexity   : O(b^(m/2)) in best case scenarios.")
    print(f"Space Complexity  : O(m) -> depends on depth of the tree (3)")