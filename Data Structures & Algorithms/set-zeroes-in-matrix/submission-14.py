class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        if not matrix:
            return

        m = len(matrix)
        n = len(matrix[0])
        zero_row = False
        zero_col = False

        # first row marker
        for j in range(n):
            if matrix[0][j] == 0:
                zero_row = True
                break

        # first col marker
        for i in range(m):
            if matrix[i][0] == 0:
                zero_col = True
                break

        # saving zeroes
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0

        # rows except first
        for i in range(1, m):
            if matrix[i][0] == 0:
                for j in range(1, n):
                    matrix[i][j] = 0

        # columns except first
        for j in range(1, n):
            if matrix[0][j] == 0:
                for i in range(1, m):
                    matrix[i][j] = 0

        # first row
        if zero_row:
            for j in range(n):
                matrix[0][j] = 0

        # first col
        if zero_col:
            for i in range(m):
                matrix[i][0] = 0

"""
- Time complexity: O(m * n), where m = len(matrix) and n = len(matrix[0]).
- Space complexity: O(1)
"""