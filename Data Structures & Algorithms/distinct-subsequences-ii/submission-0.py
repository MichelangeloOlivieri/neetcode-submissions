class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        memo = {}

        def dfs(i):
            if i in memo:
                return memo[i]

            res = 1 if i > 0 else 0
            seen_chars = set()

            for j in range(i, n):
                if s[j] not in seen_chars:
                    seen_chars.add(s[j])
                    res = (res + dfs(j + 1)) % MOD

            memo[i] = res
            return res

        return dfs(0)

"""
- Time complexity: O(n**2), where n = len(s).
- Space complexity: O(n).
"""