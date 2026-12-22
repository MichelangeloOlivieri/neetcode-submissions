class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        
        """
        unique_rows = {}
        unique_cols = {}
        rows = {0, 1, 2}
        cols = {0, 1, 2}
        res = 0
        """

        m = len(grid)
        n = len(grid[0])
        unique_rows = {}
        unique_cols = {}
        rows = set()
        cols = set()
        total = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    total += 1
                    if i not in rows and j not in cols:
                        unique_rows[i] = j
                        unique_cols[j] = i
                    elif i in rows and i in unique_rows:
                        col = unique_rows[i]
                        del unique_rows[i]
                        del unique_cols[col]
                    elif j in cols and j in unique_cols:
                        row = unique_cols[j]
                        del unique_rows[row]
                        del unique_cols[j]
                    rows.add(i)
                    cols.add(j)

        return total - len(unique_rows)

"""
- Time complexity: O(m * n), where m = len(grid) and n = len(grid[0]).
- Space complexity: O(m * n).
"""