class Solution:
    def totalNQueens(self, n: int) -> int:
        
        cols = set()
        diags = set()
        antidiags = set()

        def backtrack(i, j):
            if j in cols or i + j in diags or i - j in antidiags:
                return 0
            if i == n - 1:
                return 1

            cols.add(j)
            diags.add(i + j)
            antidiags.add(i - j)
            res = sum(backtrack(i + 1, j) for j in range(n))
            cols.remove(j)
            diags.remove(i + j)
            antidiags.remove(i - j)
            return res

        return sum(backtrack(0, j) for j in range(n))

"""
- Time complexity: O(n!).
- Space complexity: O(n).
"""