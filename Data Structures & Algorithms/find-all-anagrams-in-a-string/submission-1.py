class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        
        """
        - count frequencies in p
        - use l and r: expand until you have minimum frequency in every character, shrink until you have too much in some character; if there is a match, save.
        """
        
        res = []
        l = 0
        r = 0
        sub_count = defaultdict(int)
        p_count = Counter(p)
        have = 0
        need = len(p_count)
        more = 0

        """
        s="cbaebabacd"
        p="abc"
        p_count = {"a" : 1, "b" : 1, "c" : 1}
        need = 3

        s = "cbaebabacd"
               ^
        sub_count = {"c" : 1, "b" : 1, "a" : 1}
        have = 3
        more = 0
        res = [1]
        """

        while r < len(s):
            while r < len(s) and have < need:
                sub_count[s[r]] += 1
                if sub_count[s[r]] == p_count[s[r]]:
                    have += 1
                if sub_count[s[r]] == p_count[s[r]] + 1:
                    more += 1
                r += 1

            while more > 0:
                sub_count[s[l]] -= 1
                if sub_count[s[l]] == p_count[s[l]]:
                    more -= 1
                if sub_count[s[l]] == p_count[s[l]] - 1:
                    have -= 1
                l += 1

            if have == need and more == 0:
                res.append(l)
                sub_count[s[l]] -= 1
                if sub_count[s[l]] == p_count[s[l]]:
                    more -= 1
                if sub_count[s[l]] == p_count[s[l]] - 1:
                    have -= 1
                l += 1

        return res

"""
- Time complexity: O(n), where n = len(s).
- Spcace complexity: O(1).
"""