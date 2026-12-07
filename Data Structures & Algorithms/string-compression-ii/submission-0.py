class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:

        memo = {}

        def dfs(i, rem, prev, prev_count):
            if rem < 0:
                return float("inf")
            if i == len(s):
                return 0
            if (i, rem, prev, prev_count) in memo:
                return memo[(i, rem, prev, prev_count)]

            # if current == prev, keep the run going
            if s[i] == prev:
                incr = 1 if prev_count in [1, 9, 99] else 0
                res = incr + dfs(i + 1, rem, prev, prev_count + 1)
            # else, decide between delete or keep
            else:
                delete = dfs(i + 1, rem - 1, prev, prev_count)
                keep = 1 + dfs(i + 1, rem, s[i], 1)
                res = min(delete, keep)

            memo[(i, rem, prev, prev_count)] = res
            return res

        return dfs(0, k, "", 0)

"""
- Time complexity: O(k * n**2), where n = len(s).
- Space complexity: O(k * n**2).
"""