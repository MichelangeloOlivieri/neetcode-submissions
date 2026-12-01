class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        m = len(text1)
        n = len(text2)
        memo = {}

        def dfs(i, j):
            if i == m or j == n:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]

            length = 0
            # works against "ba" & "bba" because subSEQUENCES are not contiguous: so you can immediately jump to the next letter (and skip it in case)
            if text1[i] == text2[j]:
                length = 1 + dfs(i + 1, j + 1)
            else:
                length = max(dfs(i + 1, j), dfs(i, j + 1))

            memo[(i, j)] = length
            return memo[(i, j)]

        return dfs(0, 0)

"""
- Time complexity O(m * n), where m = len(text1) and n = len(text2).
- Space complexity O(m * n)
"""