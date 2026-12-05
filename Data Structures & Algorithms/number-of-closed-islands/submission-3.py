class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n + 1))
        self.size = [1] * (n + 1)

    def find(self, u: int) -> int:
        if u != self.parent[u]:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u: int, v: int) -> None:
        ru, rv = self.find(u), self.find(v)
        if ru == rv:
            return
        
        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru

        self.parent[rv] = ru
        self.size[ru] += self.size[rv]

class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])
        sink = m * n
        dsu = DSU(sink)

        def compute(r: int, c: int) -> int:
            return r * n + c

        """
        grid = [[1, 0, 1, 1],
                [1, 1, 0, 1],
                [1, 0, 0, 1],
                [0, 1, 1, 0]]
        
        sink.size = 2
        (1, 2).size = 3
        """

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    index = compute(i, j)
                    # sink if necessary
                    if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                        dsu.union(sink, index)
                    # look at the neighbours
                    if i + 1 < m and grid[i + 1][j] == 0:
                        dsu.union(index, compute(i + 1, j))
                    if j + 1 < n and grid[i][j + 1] == 0:
                        dsu.union(index, compute(i, j + 1))

        res = 0
        border_root = dsu.find(sink)

        for i in range(1, m - 1):
            for j in range(1, n - 1):
                if grid[i][j] == 0:
                    index = compute(i, j)
                    if dsu.parent[index] == index and index != border_root:
                        res += 1

        return res

"""
- Time complexity: O(m * n), where m = len(grid) and n = len(grid[0]).
- Space complexity: O(m * n).
"""