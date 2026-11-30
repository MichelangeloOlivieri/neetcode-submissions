class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(s) < len(t) or len(t) == 0:
            return ""

        t_freq = {}
        for c in t:
            t_freq[c] = t_freq.get(c, 0) + 1

        window_freq = {}
        have = 0
        need = len(t_freq)
        res = (float('inf'), (-float('inf'), float('inf')))

        n = len(s)
        l = 0
        r = 0
        while r < n:
            new_char = s[r]
            window_freq[new_char] = window_freq.get(new_char, 0) + 1
            # check if there is a new match
            if window_freq[new_char] == t_freq.get(new_char, float('inf')):
                have += 1

            while have == need:
                if r - l + 1 < res[0]:
                    res = (r - l + 1, (l, r))
        
                old_char = s[l]
                # decreasing char frequency
                window_freq[old_char] -= 1
                if window_freq[old_char] == 0:
                    del window_freq[old_char]
                # updating have
                if window_freq.get(old_char, 0) < t_freq.get(old_char, -float('inf')):
                        have -= 1

                l += 1

            r += 1

        left = res[1][0]
        right = res[1][1]

        return s[left : right + 1] if res[0] != float('inf') else ""

"""
- Time complexity: O(m + n), where m = len(s) and n = len(t).
- Space complexity: O(k), where k = #{letters in the alphabet}
"""