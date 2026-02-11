def knapsack(values, weights, W):
    n = len(values)
    # DP table: (n+1) x (W+1)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill table
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                # Either include the item or exclude it
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], 
                               dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][W]


# Example usage
values = [60, 100, 120]  # item values
weights = [10, 20, 30]   # item weights
W = 50                   # knapsack capacity

print("Maximum value in Knapsack =", knapsack(values, weights, W))