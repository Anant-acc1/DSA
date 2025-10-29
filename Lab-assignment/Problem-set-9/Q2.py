def LCS(X:str, Y:str):
    len_x = len(X)
    len_y = len(Y)
    table = [[0 for x in range(len_y + 1)] for y in range(len_x + 1)]

    for i in range(1, len_x + 1):
        for j in range(1, len_y + 1):
            if X[i - 1] == Y[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    return table

def AllLCS(table, X: str, Y: str) -> set:
    len_x, len_y = len(X), len(Y)

    if len_x == 0 or len_y == 0:
        return {""}

    if X[-1] == Y[-1]:
        prev = AllLCS(table, X[:-1], Y[:-1])
        return {s + X[-1] for s in prev}

    results = set()
    if table[len_x][len_y] == table[len_x][len_y - 1]:
        results |= AllLCS(table, X, Y[:-1])
    if table[len_x][len_y] == table[len_x - 1][len_y]:
        results |= AllLCS(table, X[:-1], Y)
    return results

def ShowLCS(X:str, Y:str):
    table = LCS(X, Y)
    print('    "',end='')
    for i in Y:
        print(f"  {i}", end='')
    print('\n": ',end='')
    print(table[0])
    for i, row in enumerate(table[1:]):
        print(f"{X[i]}: {row}")
    s = ''
    i, j = len(X), len(Y)
    x, y = [], []
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            s = X[i - 1] + s
            x.append(i - 1)
            y.append(j - 1)
            i -= 1
            j -= 1
        elif table[i - 1][j] > table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    print(f"Possible LCS: {s}")
    print(f"Length of LCS: {len(s)}")
    print(f"Indices in X: {x[::-1]}")
    print(f"Indices in Y: {y[::-1]}")
    return table, s

# X, Y = "BCD", "ABCDEFGH"
# X, Y = "RUPTURE", "STRUCTURE"
X, Y = "ABCBDAB", "BDCAB"
t, s = ShowLCS(X, Y)
print(AllLCS(t, X, Y))
