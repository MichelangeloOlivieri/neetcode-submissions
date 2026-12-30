class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        s_count = Counter(s)
        t_count = Counter(t)

        for c in t_count:
            if t_count[c] != s_count[c]:
                return c

        return ""

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(1).
"""