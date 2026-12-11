class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        m = len(s)
        n = len(p)
        if m < n:
            return []

        sub_count = [0] * 26
        p_count = [0] * 26
        for c1, c2 in zip(s, p):
            sub_count[ord(c1) - ord("a")] += 1
            p_count[ord(c2) - ord("a")] += 1

        res = [] 
        if sub_count == p_count:
            res.append(0)

        for r in range(n, m):
            sub_count[ord(s[r]) - ord("a")] += 1
            sub_count[ord(s[r - n]) - ord("a")] -= 1
            if sub_count == p_count:
                res.append(r - n + 1)

        return res

"""
- Time complexity: O(n), where n = len(s).
- Spcace complexity: O(1).
"""