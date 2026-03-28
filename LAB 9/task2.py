variables = ['WA', 'NT', 'Q', 'NSW', 'V', 'SA', 'T']
domains = {var: ['red', 'green', 'blue'] for var in variables}
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

def revise(domains, xi, xj):
    revised = False
    for x in domains[xi][:]:
        if all(x == y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True
    return revised

def ac3(variables, domains, neighbors):
    queue = []
    for xi in variables:
        for xj in neighbors[xi]:
            queue.append((xi, xj))
            
    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))
                    
    return True

is_consistent = ac3(variables, domains, neighbors)

if is_consistent:
    print("The problem is Arc Consistent.")
    print("Reduced Domains after AC-3:", domains)
else:
    print("The problem is NOT Arc Consistent.")