class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(s) < len(t) or len(t) == 0:
            return ""

        freq_t = {}
        for c in t:
            freq_t[c] = freq_t.get(c, 0) + 1

        
        """
        s = "ACBAB"
             ^
        t = "AB"
        
        freq_substr = {"A" : 1}
        have = 1
        need = 2
        """

        n = len(s)
        l = 0
        r = 0
        freq_substr = {}
        have = 0
        need = len(freq_t)
        res = (float('inf'), "")

        while r < n:
            new_char = s[r]
            freq_substr[new_char] = freq_substr.get(new_char, 0) + 1

            if freq_substr[new_char] == freq_t.get(new_char, float('inf')):
                have += 1

            """
            s = "OUZODYXAZV", t = "XYZ"
                  ^    ^
            freq_substr = {O : 1, U : 1, Z : 1, D : 1, Y : 1, X : 1}
            freq_t = {"X" : 1, "Y" : 1, "Z" : 1} 
            have = 3
            need = 3
            """

            while have == need:
                if r - l + 1 < res[0]:
                    res = (r - l + 1, s[l : r + 1])
        
                old_char = s[l]
                # decreasing char frequency
                if freq_substr[old_char] >= 1:
                    freq_substr[old_char] -= 1
                elif freq_substr[old_char] == 1:
                    del freq_substr[old_char]
                # updating have
                if freq_substr.get(old_char, 0) < freq_t.get(old_char, -float('inf')):
                        have -= 1

                l += 1

            r += 1

        return res[1]