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

def backtrack(assignment, variables, domains, neighbors):
    if len(assignment) == len(variables):
        return assignment
    
    unassigned_vars = [v for v in variables if v not in assignment]
    var = unassigned_vars[0]
    
    for value in domains[var]:
        is_consistent = True
        for neighbor in neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == value:
                is_consistent = False
                break
        
        if is_consistent:
            assignment[var] = value
            
            result = backtrack(assignment, variables, domains, neighbors)
            if result is not None:
                return result
                
            del assignment[var]
            
    return None

solution1 = backtrack({}, variables, domains, neighbors)
print("Solution:", solution1)