def knapsack(values, weights, W, n):
    # Create DP table
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Build table dp[][] in bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], values[i-1] + dp[i-1][w - weights[i-1]])
            else:
                dp[i][w] = dp[i-1][w]

    # Backtracking to find chosen items
    chosen_items = []
    res = dp[n][W]
    w = W
    for i in range(n, 0, -1):
        if res <= 0:
            break
        if res == dp[i-1][w]:
            continue  # item not included
        else:
            chosen_items.append(i-1)  # item included
            res -= values[i-1]
            w -= weights[i-1]

    return dp[n][W], chosen_items

# Driver Code
if __name__ == "__main__":
    values = [60, 140, 120]   # profit of items
    weights = [10, 50, 30]    # weight of items
    W = 50                   # capacity of knapsack
    n = len(values)

    max_value, chosen = knapsack(values, weights, W, n)

    print("Maximum value in Knapsack:", max_value)
    print("Items chosen (0-indexed):", chosen)