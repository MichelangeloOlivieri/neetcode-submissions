class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        if not matrix:
            return []

        m = len(matrix)
        n = len(matrix[0])
        res = []

        def dfs(i, j, direction):
            nonlocal m, n
            if i < 0 or i >= m or j < 0 or j >= n or matrix[i][j] == "#":
                return

            res.append(matrix[i][j])
            matrix[i][j] = "#"
    
            if direction == "right":
                if j < n - 1 and matrix[i][j + 1] != "#":
                    dfs(i, j + 1, "right")
                else:
                    dfs(i + 1, j, "down")
            elif direction == "down":
                if i < m - 1 and matrix[i + 1][j] != "#":
                    dfs(i + 1, j, "down")
                else:
                    dfs(i, j - 1, "left")
            elif direction == "left":
                if j > 0 and matrix[i][j - 1] != "#":
                    dfs(i, j - 1, "left")
                else:
                    dfs(i - 1, j, "up")
            elif direction == "up":
                if i > 0 and matrix[i - 1][j] != "#":
                    dfs(i - 1, j, "up")
                else:
                    dfs(i, j + 1, "right")


        dfs(0, 0, "right")
        return res