from collections import deque

class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:

        if not grid:
            return 0

        m = len(grid)
        n = len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        def bfs(r, c):
            q = deque([(r, c)])
            grid[r][c] = 1
            ans = 1

            while q:
                r, c = q.popleft()
                if r == 0 or r == m - 1 or c == 0 or c == n - 1:
                    ans = 0
                for dr, dc in directions:
                    new_r, new_c = r + dr, c + dc
                    if (0 <= new_r <= m - 1 and 
                        0 <= new_c <= n - 1 and
                        grid[new_r][new_c] == 0):
                            q.append((new_r, new_c))
                            grid[new_r][new_c] = 1

            return ans

        res = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    res += bfs(i, j)

        return res

"""
- Time complexity: O(m * n), where m = len(grid) and n = len(grid[0]).
- Space complexity: O(m * n).
"""