def palindrome_partitioner(s: str) -> int:
    memo = {}

    def cuts(i):
        if s[i:] == s[i:][::-1]:
            return 0
        if i not in memo:
            memo[i] = 1 + min(cuts(j) for j in range(i + 1, len(s))
                              if s[i:j] == s[i:j][::-1])
        return memo[i]

    return cuts(0)

print(palindrome_partitioner("aab"))  # Expected: 1
print(palindrome_partitioner("aba"))  # Expected: 0
print(palindrome_partitioner("abc"))  # Expected: 2
