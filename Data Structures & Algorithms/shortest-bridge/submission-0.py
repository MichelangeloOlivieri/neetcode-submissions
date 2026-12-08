class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:

        n = len(grid)
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        for i in range(n):
            for j in range(n):
                grid[i][j] = float('inf') if grid[i][j] == 0 else -1

        def change(r, c):
            grid[r][c] = -2
            q = deque()
            q.append((r, c))

            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    new_r, new_c = r + dr, c + dc
                    if (0 <= new_r <= n - 1 and
                        0 <= new_c <= n - 1 and
                        grid[new_r][new_c] == -1):
                            grid[new_r][new_c] = -2
                            q.append((new_r, new_c))

        found = False
        for i in range(n):
            for j in range(n):
                if grid[i][j] == -1:
                    change(i, j)
                    found = True
                    break
            if found:
                break

        def compute(r, c):
            grid[r][c] = 0
            q = deque()
            q.append((r, c))
            
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    new_r, new_c = r + dr, c + dc
                    if (0 <= new_r <= n - 1 and
                        0 <= new_c <= n - 1):
                            if grid[new_r][new_c] == -1:
                                grid[new_r][new_c] = 0
                                q.appendleft((new_r, new_c))
                            elif grid[new_r][new_c] == float('inf'):
                                grid[new_r][new_c] = grid[r][c] + 1
                                q.append((new_r, new_c))
                            elif grid[new_r][new_c] == -2:
                                return grid[r][c]

            return -1

        for i in range(n):
            for j in range(n):
                if grid[i][j] == -1:
                    return compute(i, j)

        return 0

"""
- Time complexity: O(n**2), where n = len(grid).
- Space complexity: O(n**2).
"""