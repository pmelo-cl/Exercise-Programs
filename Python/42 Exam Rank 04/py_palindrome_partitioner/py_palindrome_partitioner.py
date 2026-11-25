def palindrome_partitioner(s: str) -> int:
    n = len(s)
    if n <= 1:
        return 0

    is_pal = [[False] * n for _ in range(n)]

    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i <= 2 or is_pal[i + 1][j - 1]):
                is_pal[i][j] = True

    cuts = [0] * (n + 1)
    cuts[0] = -1

    for i in range(1, n + 1):
        cuts[i] = i - 1

        for j in range(i):
            if is_pal[j][i - 1]:
                cuts[i] = min(cuts[i], cuts[j] + 1)

    return cuts[n]

print(palindrome_partitioner("aab"))  # Expected: 1
print(palindrome_partitioner("aba"))  # Expected: 0
print(palindrome_partitioner("abc"))  # Expected: 2