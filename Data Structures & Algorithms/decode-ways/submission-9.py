class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)
        memo = {}

        def dfs(i):
            if i == n:
                return 1
            if s[i] == "0":
                return 0
            if i in memo:
                return memo[i]

            ways = dfs(i + 1)
            if i + 1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i + 1] <= "6"):
                ways += dfs(i + 2)
                
            memo[i] = ways
            return ways

        return dfs(0)

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(n).
"""