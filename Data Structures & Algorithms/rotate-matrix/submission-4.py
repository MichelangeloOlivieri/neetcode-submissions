class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        # transpose, then reverse each row
        n = len(matrix)
        
        # transpose
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # reverse each row
        for i in range(n):
            for j in range(n // 2):
                matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]

"""
- Time complexity: O(n**2), where n = len(matrix).
- Space complexity: O(1).
"""