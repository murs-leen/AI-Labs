import copy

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

def forward_checking(assignment, variables, current_domains, neighbors):
    if len(assignment) == len(variables):
        return assignment
        
    unassigned_vars = [v for v in variables if v not in assignment]
    var = unassigned_vars[0]
    
    for value in current_domains[var]:
        is_consistent = True
        for neighbor in neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == value:
                is_consistent = False
                break
                
        if is_consistent:
            assignment[var] = value
            local_domains = copy.deepcopy(current_domains)
            domain_wipeout = False
            
            for neighbor in neighbors[var]:
                if neighbor not in assignment:
                    if value in local_domains[neighbor]:
                        local_domains[neighbor].remove(value)
                    if len(local_domains[neighbor]) == 0:
                        domain_wipeout = True
                        break
            
            if not domain_wipeout:
                result = forward_checking(assignment, variables, local_domains, neighbors)
                if result is not None:
                    return result
                    
            del assignment[var]
            
    return None

solution3 = forward_checking({}, variables, domains, neighbors)
print("Solution:", solution3)