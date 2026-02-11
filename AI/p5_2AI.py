import heapq
import time

class State:
    def __init__(self, position, fruits, path, cost):
        self.position = position       # (x, y)
        self.fruits = fruits           # remaining fruits
        self.path = path               # path taken so far
        self.cost = cost               # g(n)
    
    def __lt__(self, other):
        return self.cost < other.cost   # Priority based only on g(n)

def fruit_collector_dijkstra(start, fruits):
    start_time = time.perf_counter()
    
    pq = []
    initial_state = State(start, frozenset(fruits), [start], 0)
    heapq.heappush(pq, (0, initial_state))
    
    visited = set()
    nodes_explored = 0
    
    while pq:
        _, current = heapq.heappop(pq)
        nodes_explored += 1
        
        if not current.fruits:  # all fruits collected
            end_time = time.perf_counter()
            exec_time = (end_time - start_time) * 1000  # in ms
            
            # Complexity estimation
            V = len(visited)
            E = V * 4
            time_complexity = f"O(E log V) ≈ O({E} log {V})"
            space_complexity = f"O(V + E) ≈ O({V + E})"
            
            return (current.path, current.cost, nodes_explored, exec_time, 
                    time_complexity, space_complexity)
        
        if (current.position, current.fruits) in visited:
            continue
        visited.add((current.position, current.fruits))
        
        x, y = current.position
        # possible moves: up, down, left, right
        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            new_pos = (x+dx, y+dy)
            new_fruits = set(current.fruits)
            
            if new_pos in new_fruits:
                new_fruits.remove(new_pos)
            
            g = current.cost + 1  # Only g(n), no h(n)
            
            new_state = State(new_pos, frozenset(new_fruits), current.path+[new_pos], g)
            heapq.heappush(pq, (g, new_state))
    
    return None, None, nodes_explored, None, None, None


# ---------------- Example Run ----------------
start = (0, 0)
fruits = [(2, 2), (3, 1), (1, 1)]

path, cost, explored, exec_time, t_complex, s_complex = fruit_collector_dijkstra(start, fruits)

print("Optimal Path:", path)
print("Total Steps:", cost)
print("Nodes Explored:", explored)
print(f"Execution Time: {exec_time:.4f} ms")
print("Time Complexity:", t_complex)
print("Space Complexity:", s_complex)