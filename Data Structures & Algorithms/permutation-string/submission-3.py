class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        need = {}
        for c in s1:
            need[c] = need.get(c, 0) + 1

        window = {}
        l = 0
        n = len(s2)

        for r in range(n):
            c = s2[r]
            window[c] = window.get(c, 0) + 1

            # un carattere in eccesso (o estraneo): restringo da sinistra
            while window[c] > need.get(c, 0):
                window[s2[l]] -= 1
                l += 1

            if r - l + 1 == len(s1):
                return True

        return False
    
"""
- Time complexity: O(n), where n = len(s2).
- Space complexity: O(k), where k = #{letters of the chosen alphabet}.
"""