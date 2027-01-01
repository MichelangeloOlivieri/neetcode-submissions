class Solution:
    def minMoves(self, notes: List[int]) -> int:
        low = high = notes[0]
        moves = 0
        for note in notes:
            low = min(low, note)
            high = max(high, note)
            if high - low >= 5:
                moves += 1
                low = high = note
        return moves

"""
- Time complexity: O(n), where n = len(notes).
- Space complexity: O(1).
"""