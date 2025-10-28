def maxMoves(grid):
   
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]

    for row in range(m):
        for col in range(n):
            if row == 0:
                dp[row][col] = 1
            else:
                max_moves = 0
                for prev_row in range(row):
                    if grid[prev_row][col] < grid[row][col]:
                        max_moves = max(max_moves, dp[prev_row][col])

                dp[row][col] = max_moves + 1

    return max(dp[m - 1])


