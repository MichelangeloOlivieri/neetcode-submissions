class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)
        memo = {}
        
        def dfs(i):
            if i == n:
                return 1
            if i == n - 1:
                return 1 if s[i] != "0" else 0
            if i in memo:
                return memo[i]

            ways = 0

            if s[i] == "0":
                ways = 0
            elif s[i] == "1" or (s[i] == "2" and s[i + 1] <= "6"):
                ways = dfs(i + 1) + dfs(i + 2)
            elif s[i] >= "2":
                ways = dfs(i + 1)

            memo[i] = ways
            return memo[i]         

        return dfs(0)

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(n).
"""