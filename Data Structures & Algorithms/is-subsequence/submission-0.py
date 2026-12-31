class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        m = len(s)
        n = len(t)

        if m > n:
            return False
        
        i = 0
        j = 0
        while i < m:
            if j == n:
                return False
            if s[i] == t[j]:
                i += 1
            j += 1

        return True

"""
- Time complexity: O(n), where n = len(t).
- Space complexity: O(1).
"""