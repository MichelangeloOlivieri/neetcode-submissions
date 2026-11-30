class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freq = {}
        l = 0
        n = len(s)
        res = 0
        max_freq = 0

        for r in range(n):
            freq[s[r]] = 1 + freq.get(s[r], 0)
            max_freq = max(max_freq, freq[s[r]])
            # does not matter if max_freq is not real: it was in the past (cfr. "ABCAD": when right pointer is at "D", left is at the first "A" and increases, giving a falsely valid window of the same size, but it does not matter since either you get the max frequency you need or you will not increase said window in length)
            if (r - l + 1) - max_freq > k:
                freq[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)

        return res

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(A), where A = #{letters in the alphabet}.
"""