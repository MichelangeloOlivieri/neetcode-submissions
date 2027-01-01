class Solution:
    def minMoves(self, notes: List[int]) -> int:
        res = 0
        keys = set()

        for n in notes:
            for prev in keys:
                if abs(n - prev) > 4:
                    res += 1
                    keys.clear()
                    break
            keys.add(n)

        return res

"""
- Time complexity: O(n), where n = len(notes).
- Space complexity: O(1).
"""