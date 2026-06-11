# Route Cost Optimization using Dynamic Programming

def min_cost_path(grid):
    rows = len(grid)
    cols = len(grid[0])

    # DP table to store minimum cost up to each cell
    dp = [[0] * cols for _ in range(rows)]

    # Path tracker to reconstruct optimal route
    path = [[None] * cols for _ in range(rows)]

    # Initialize starting point
    dp[0][0] = grid[0][0]

    # Fill first row
    for j in range(1, cols):
        dp[0][j] = dp[0][j-1] + grid[0][j]
        path[0][j] = (0, j-1)

    # Fill first column
    for i in range(1, rows):
        dp[i][0] = dp[i-1][0] + grid[i][0]
        path[i][0] = (i-1, 0)

    # Fill rest of the DP table
    for i in range(1, rows):
        for j in range(1, cols):
            if dp[i-1][j] < dp[i][j-1]:
                dp[i][j] = dp[i-1][j] + grid[i][j]
                path[i][j] = (i-1, j)
            else:
                dp[i][j] = dp[i][j-1] + grid[i][j]
                path[i][j] = (i, j-1)

    # Reconstruct optimal route
    route = []
    i, j = rows-1, cols-1
    while True:
        route.append((i, j))
        if path[i][j] is None:  # stop at start
            break
        i, j = path[i][j]

    route.reverse()

    return dp, dp[rows-1][cols-1], route


# Main program
grid = [
    [1, 3, 5],
    [2, 1, 2],
    [4, 3, 1]
]

print("Transportation Cost Grid")
for row in grid:
    print(" ".join(map(str, row)))

dp, min_cost, route = min_cost_path(grid)

print("\nDynamic Programming Table")
for row in dp:
    print(" ".join(map(str, row)))

print(f"\nMinimum Transportation Cost = {min_cost}\n")

print("Optimal route:")
print(" -> ".join(str(cell) for cell in route))

print("\nCost calculation:")
print(" + ".join(str(grid[i][j]) for (i, j) in route) + f" = {min_cost}")