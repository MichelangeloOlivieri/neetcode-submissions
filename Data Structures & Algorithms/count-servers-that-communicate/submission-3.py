class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])
        row_count = [0] * m
        col_count = [0] * n

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    row_count[i] += 1
                    col_count[j] += 1

        res = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and (row_count[i] > 1 or col_count[j] > 1):
                    res += 1

        return res

"""
- Time complexity: O(m * n), where m = len(grid) and n = len(grid[0]).
- Space complexity: O(m + n).
"""