class Solution:
    def totalNQueens(self, n: int) -> int:
        
        # backtracking with a global state
        cols = set()
        diags = set()
        antidiags = set()

        res = 0
        def backtrack(i):
            nonlocal res
            if i == n:
                res += 1
                return

            for j in range(n):
                if j in cols or i + j in diags or i - j in antidiags:
                    continue
                # choose
                cols.add(j)
                diags.add(i + j)
                antidiags.add(i - j)
                # explore
                backtrack(i + 1)
                # unchoose
                cols.remove(j)
                diags.remove(i + j)
                antidiags.remove(i - j)

        backtrack(0)
        return res

"""
- Time complexity: O(n!).
- Space complexity: O(n).
"""