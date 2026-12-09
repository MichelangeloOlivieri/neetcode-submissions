class Solution:
    def totalNQueens(self, n: int) -> int:
        
        # backtracking without a global state
        cols = 0
        diags = 0
        antidiags = 0

        def backtrack(i, j):
            nonlocal cols
            nonlocal diags
            nonlocal antidiags
            if cols & (1 << j) or diags & (1 << i + j) or antidiags & (1 << i - j + n):
                return 0
            if i == n - 1:
                return 1

            # choose
            cols |= 1 << j
            diags |= 1 << i + j
            antidiags |= 1 << i - j + n
            # explore
            res = sum(backtrack(i + 1, j) for j in range(n))
            # unchoose
            cols &= ~(1 << j)
            diags &= ~(1 << i + j)
            antidiags &= ~(1 << i - j + n)
            return res

        return sum(backtrack(0, j) for j in range(n))

"""
- Time complexity: O(n!).
- Space complexity: O(n).
"""