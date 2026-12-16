class Solution:
    def minChanges(self, s: str) -> int:

        res = 0
        for i in range(0, len(s), 2):
            if s[i] != s[i + 1]:
                res += 1

        return res

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(1).
"""