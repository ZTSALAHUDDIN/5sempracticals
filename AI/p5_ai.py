import heapq
import time

class State:
    def __init__(self, position, fruits, path, cost):
        self.position = position       # (x, y)
        self.fruits = fruits           # remaining fruits
        self.path = path               # path taken so far
        self.cost = cost               # g(n)
    
    def __lt__(self, other):
        return self.cost < other.cost

# Manhattan Distance Heuristic (h(n))
def heuristic(pos, fruits):
    if not fruits:
        return 0
    return min(abs(pos[0]-fx) + abs(pos[1]-fy) for fx, fy in fruits)

def fruit_collector(start, fruits):
    start_time = time.perf_counter()   # execution timer start
    
    pq = []
    initial_state = State(start, frozenset(fruits), [start], 0)
    heapq.heappush(pq, (0, initial_state))
    
    visited = set()
    nodes_explored = 0
    
    while pq:
        _, current = heapq.heappop(pq)
        nodes_explored += 1   # track nodes
        
        if not current.fruits:  # all fruits collected
            end_time = time.perf_counter()
            exec_time = (end_time - start_time) * 1000  # in ms
            
            # Complexity estimation
            V = len(visited)  # number of states visited
            E = V * 4         # approx (each state expands 4 neighbors)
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
            
            g = current.cost + 1
            h = heuristic(new_pos, new_fruits)
            f = g + h
            
            new_state = State(new_pos, frozenset(new_fruits), current.path+[new_pos], g)
            heapq.heappush(pq, (f, new_state))
    
    return None, None, nodes_explored, None, None, None


# ---------------- Example Run ----------------
start = (0, 0)
fruits = [(2, 2), (3, 1), (1, 1)]

path, cost, explored, exec_time, t_complex, s_complex = fruit_collector(start, fruits)

print("Optimal Path:", path)
print("Total Steps:", cost)
print("Nodes Explored:", explored)
print(f"Execution Time: {exec_time:.4f} ms")
print("Time Complexity:", t_complex)
print("Space Complexity:", s_complex)

# start = (0, 0)
# fruits = [(5, 5), (3, 6), (7, 8)]

# path, cost, explored, exec_time, t_complex, s_complex = fruit_collector(start, fruits)

# print("Optimal Path:", path)
# print("Total Steps:", cost)
# print("Nodes Explored:", explored)
# print(f"Execution Time: {exec_time:.4f} ms")
# print("Time Complexity:", t_complex)
# print("Space Complexity:", s_complex)

# start = (2, 1)
# fruits = [(2, 5), (4, 6), (3, 4)]

# path, cost, explored, exec_time, t_complex, s_complex = fruit_collector(start, fruits)

# print("Optimal Path:", path)
# print("Total Steps:", cost)
# print("Nodes Explored:", explored)
# print(f"Execution Time: {exec_time:.4f} ms")
# print("Time Complexity:", t_complex)
# print("Space Complexity:", s_complex)