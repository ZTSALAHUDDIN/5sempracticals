import math
import heapq
import time
# Coordinates (lat, lon) of some countries (capital city coordinates, approx).Each country is represented by (latitude, longitude) of its capital. These will be used to calculate straight-line distance (heuristic h(n)).
country_coords = {
    "India": (28.6139, 77.2090),        # New Delhi
    "China": (39.9042, 116.4074),       # Beijing
    "Russia": (55.7558, 37.6173),       # Moscow
    "USA": (38.9072, -77.0369),         # Washington DC
    "UK": (51.5074, -0.1278),           # London
    "Germany": (52.5200, 13.4050),      # Berlin
    "France": (48.8566, 2.3522),        # Paris
    "Japan": (35.6895, 139.6917)        # Tokyo
}
def input_graph(): # Function to take user input for g(n) (graph edges with costs)
    graph = {}
    print("\nEnter distances between connected countries (g(n)):")

    edges = [
        ("India", "China"),
        ("India", "Russia"),
        ("India", "USA"),
        ("India", "UK"),
        ("China", "Japan"),
        ("China", "Russia"),
        ("Russia", "Germany"),
        ("Germany", "France"),
        ("France", "UK"),
        ("UK", "USA"),
        ("USA", "Japan")
    ]

    for (u, v) in edges:
        cost = int(input(f"Distance between {u} and {v}: "))
        if u not in graph:
            graph[u] = {}
        if v not in graph:
            graph[v] = {}
        graph[u][v] = cost
        graph[v][u] = cost  # undirected

    return graph

# Heuristic: Euclidean distance (straight line in km approx)Uses Euclidean distance formula:h(n) = \sqrt{(x1-x2)^2 + (y1-y2)^2} * 111
# Multiplying by 111 converts degree difference → kilometers. This is the heuristic (h(n)) for A*.
def euclidean_heuristic(c1, c2):
    x1, y1 = country_coords[c1]
    x2, y2 = country_coords[c2]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2) * 111  # degrees → km
def a_star_search(graph, start, goal): # A* Algorithm. open_set = priority queue (min-heap), stores (f(n), node). Start node is inserted with f = 0.
    start_time = time.perf_counter()
    
    open_set = []
    heapq.heappush(open_set, (0, start))
    
    came_from = {}
    g_score = {country: float("inf") for country in country_coords}
    g_score[start] = 0
    
    f_score = {country: float("inf") for country in country_coords}
    f_score[start] = euclidean_heuristic(start, goal)
    
    nodes_expanded = 0
    
    while open_set:
        _, current = heapq.heappop(open_set)
        nodes_expanded += 1
        
        if current == goal:
            # reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            end_time = time.perf_counter()
            exec_time = (end_time - start_time) * 1000  # ms
            
            # Complexity
            V = len(country_coords)
            E = sum(len(v) for v in graph.values()) // 2
            time_complexity = f"O(E log V) ≈ O({E} log {V})"
            space_complexity = f"O(V + E) ≈ O({V + E})"
            
            return path[::-1], g_score[goal], exec_time, time_complexity, space_complexity, nodes_expanded
        
        for neighbor, cost in graph.get(current, {}).items():
            tentative_g = g_score[current] + cost
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + euclidean_heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))
    
    return None, float("inf"), None, None, None, nodes_expanded


# ---------------- Example Run ----------------
if __name__ == "__main__":
    graph = input_graph()
    
    start_country = "China"
    goal_country = "France"
    
    path, distance, exec_time, t_complex, s_complex, expanded = a_star_search(graph, start_country, goal_country)
    
    print(f"\nShortest path from {start_country} to {goal_country}: {path}")
    print(f"Total distance (g(n)): {distance} km")
    print(f"Execution time: {exec_time:.4f} ms")
    print(f"Nodes expanded: {expanded}")
    print(f"Time Complexity: {t_complex}")
    print(f"Space Complexity: {s_complex}")