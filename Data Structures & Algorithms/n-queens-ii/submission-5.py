class Solution:
    def totalNQueens(self, n: int) -> int:
        
        # backtracking with a global state
        cols = 0
        diags = 0
        antidiags = 0

        res = 0
        def backtrack(i):
            nonlocal res
            nonlocal cols
            nonlocal diags
            nonlocal antidiags
            if i == n:
                res += 1
                return

            for j in range(n):
                if cols & (1 << j) or diags & (1 << (i + j)) or antidiags & (1 << (i - j + n)):
                    continue
                    
                # choose
                cols |= 1 << j
                diags |= 1 << (i + j)
                antidiags |= 1 << (i - j + n)
                # explore
                backtrack(i + 1)
                # unchoose
                cols &= ~(1 << j)
                diags &= ~(1 << (i + j))
                antidiags &= ~(1 << (i - j + n))

        backtrack(0)
        return res
