def MatrixChain(S):
    n = len(S) - 1
    m = max(S)
    N = []
    for i in range(n):
        N.append([(0, 0)] * n)

    for i in range(1, n):
        for j in range(n - i):
            x, y = j, i + j
            # N[x][y] = (float('inf'), 0)
            N[x][y] = (m ** (n + 1), 0) # This goes in the matrix diagonally, left top to right bottom
            for k in range(x, y):
                cost = N[x][k][0] + N[k + 1][y][0] + S[x] * S[k + 1] * S[y + 1]
                if cost < N[x][y][0]:
                    N[x][y] = (cost, k)
    return N

def ShowOut(dim):
    """
    Args: dim: The dimensions of the matrices
    Returns: Table with the best possible solutions for subproblems
    """
    out = MatrixChain(dim)

    print("   ", end="")
    n = len(out)
    for i in range(n):
        print(f"   {i}   ",end=" ")
    print()

    for i, row in enumerate(out):
        print(f"{i}: {row}")

    print()
    print(PrintParentheses(out, 0, n - 1))
    print(f"\nMinimum cost: {out[0][n - 1][0]}")

    return out

def PrintParentheses(N, i, j):
    """
    Recursively prints the optimal parenthesization
    Args:
        N: The DP table with (cost, k) tuples
        i: Starting matrix index
        j: Ending matrix index
    Returns: String with parenthesized expression
    """
    # Base case: single matrix
    if i == j:
        return f"M{i}"

    # Get the split point
    k = N[i][j][1]

    # Recursively get left and right parts
    left = PrintParentheses(N, i, k)
    right = PrintParentheses(N, k + 1, j)

    # Combine with parentheses
    return f"({left} × {right})"

d = [5, 6, 4, 5, 1, 1]
# d = [3, 100, 5, 5]
# d = [10, 20, 60, 40, 30, 50]
# d = [1, 1, 1, 1000]
# d = [10, 10, 5, 10, 10, 10, 10]

ShowOut(d)