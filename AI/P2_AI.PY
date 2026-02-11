from collections import deque

def bfs_optimized(jug1_capacity, jug2_capacity, target):
    # To keep track of visited states
    visited = set()

    # Queue for BFS: stores (jug1, jug2, path)
    queue = deque()
    queue.append(((0, 0), []))  # Starting from (0, 0) with empty path
    visited.add((0, 0))

    while queue:
        (jug1, jug2), path = queue.popleft()

        # If target is reached in either jug
        if jug1 == target or jug2 == target:
            final_path = path + [(jug1, jug2)]
            print("✅ Solution found in", len(final_path), "steps:\n")
            for i, state in enumerate(final_path, 1):
                print(f"Step {i}: Jug1 = {state[0]}L, Jug2 = {state[1]}L")
            return

        # All valid next states
        next_states = set()

        # Fill Jug1
        next_states.add((jug1_capacity, jug2))
        # Fill Jug2
        next_states.add((jug1, jug2_capacity))
        # Empty Jug1
        next_states.add((0, jug2))
        # Empty Jug2
        next_states.add((jug1, 0))
        # Pour Jug1 → Jug2
        pour = min(jug1, jug2_capacity - jug2)
        next_states.add((jug1 - pour, jug2 + pour))
        # Pour Jug2 → Jug1
        pour = min(jug2, jug1_capacity - jug1)
        next_states.add((jug1 + pour, jug2 - pour))

        # Process next states
        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [(jug1, jug2)]))

    print("❌ No solution possible.")

# Example: Jug1 = 4L, Jug2 = 3L, Target = 2L
bfs_optimized(8, 9, 2)