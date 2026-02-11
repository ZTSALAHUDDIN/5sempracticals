import time

# ---------------------------
# CONSTRAINT SATISFACTION PROBLEM
# Map Coloring Problem using CSP with Backtracking
# ---------------------------

# Step 1: Define variables and domains
variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
colors = ["Red", "Green", "Blue", "White"]

# Step 2: Define adjacency constraints
neighbors = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}

# Step 3: Initialize metrics
nodes_explored = 0

# Step 4: Backtracking functions
def is_valid(assignment, var, color):
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment):
    global nodes_explored
    if len(assignment) == len(variables):
        return assignment
    
    unassigned = [v for v in variables if v not in assignment]
    var = unassigned[0]
    
    for color in colors:
        nodes_explored += 1
        if is_valid(assignment, var, color):
            assignment[var] = color
            result = backtrack(assignment)
            if result:
                return result
            assignment.pop(var)
    return None

# Step 5: Solve CSP with execution time
start_time = time.time()
solution = backtrack({})
end_time = time.time()
execution_time = (end_time - start_time) * 1000  # in ms

# Step 6: Print results
print("Solution to Map Coloring CSP:")
print(solution)
print("\n--- Execution Metrics ---")
print(f"Nodes Explored: {nodes_explored}")
print(f"Execution Time: {execution_time:.4f} ms")

# Estimate time and space complexity
V = len(variables)
E = sum(len(n) for n in neighbors.values()) // 2  # each edge counted twice
print(f"Time Complexity: O(E^V) ≈ O({E}^{V})")
print(f"Space Complexity: O(V + E) ≈ O({V + E})")