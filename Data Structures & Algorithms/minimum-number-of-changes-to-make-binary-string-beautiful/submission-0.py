class Solution:
    def minChanges(self, s: str) -> int:

        res = 0
        for i in range(len(s)):
            if i % 2 and s[i - 1] != s[i]:
                res += 1

        return res

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(1).
"""