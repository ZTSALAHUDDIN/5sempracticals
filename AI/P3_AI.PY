import heapq

# Sample dataset of clips
clips = {
    'A': {'emotion': 0.2, 'climax': 0.3, 'continuity': {'B': 0.7, 'C': 0.5, 'D': 0.6, 'E': 0.4}},
    'B': {'emotion': 0.4, 'climax': 0.6, 'continuity': {'A': 0.7, 'C': 0.8, 'D': 0.3, 'E': 0.5}},
    'C': {'emotion': 0.6, 'climax': 0.9, 'continuity': {'A': 0.5, 'B': 0.8, 'D': 0.7, 'E': 0.6}},
    'D': {'emotion': 0.5, 'climax': 0.7, 'continuity': {'A': 0.6, 'B': 0.3, 'C': 0.7, 'E': 0.8}},
    'E': {'emotion': 0.7, 'climax': 1.0, 'continuity': {'A': 0.4, 'B': 0.5, 'C': 0.6, 'D': 0.8}},
}

# Heuristic function
def heuristic(prev_id, next_id):
    prev = clips[prev_id]
    next = clips[next_id]
    emotion_gap = abs(prev['emotion'] - next['emotion'])
    continuity_score = prev['continuity'].get(next_id, 0)
    climax_score = next['climax']
    return (0.5 * (1 - emotion_gap)) + (0.3 * continuity_score) + (0.2 * climax_score)

# Best-First Search to build timeline
def best_first_timeline(start_id):
    pq = []
    heapq.heappush(pq, (-1, [start_id]))  # Use max heap with negative scores

    while pq:
        _, path = heapq.heappop(pq)
        last_clip = path[-1]
        if len(path) == len(clips):
            return path
        for next_id in clips:
            if next_id not in path:
                score = heuristic(last_clip, next_id)
                new_path = path + [next_id]
                heapq.heappush(pq, (-score, new_path))  # Max heap
    return []

# Run the optimizer
timeline = best_first_timeline('A')
print("🎞️ Optimized Video Timeline:", timeline)
