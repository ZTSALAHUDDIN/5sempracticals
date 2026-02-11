def lcs(X, Y):
    m, n = len(X), len(Y)
    
    # Create DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Build table bottom-up
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Backtrack to find the LCS string
    i, j = m, n
    lcs_str = []
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_str.append(X[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return dp[m][n], "".join(reversed(lcs_str))

# Driver Code
if __name__ == "__main__":
    X = "ABCBDCDAB"
    Y = "BDCACDBA"

    length, sequence = lcs(X, Y)
    print(f"Length of LCS: {length}")
    print(f"LCS: {sequence}")