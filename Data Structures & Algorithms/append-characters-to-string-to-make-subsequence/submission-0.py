class Solution:
    def appendCharacters(self, s: str, t: str) -> int:

        m = len(s)
        n = len(t)
        i = 0
        j = 0

        while i < m:
            if j == n:
                return 0
            if s[i] == t[j]:
                i += 1
                j += 1
            else:
                i += 1

        return n - j

"""
- Time complexity: O(max(m, n)), where m = len(s) and n = len(t).
- Space complexity: O(1).
"""