class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])
        top = 0
        bottom = m - 1

        # search the correct row
        while top <= bottom:
            row = (top + bottom) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bottom = row - 1  
            else: 
                break 

        # only row = top = bottom is allowed (within matrix[row][0] and matrix[row][-1])
        if top > bottom:
            return False

        left = 0
        right = n - 1

        # search the correct column
        while left <= right:
            mid = (left + right) // 2
            if target > matrix[row][mid]:
                left = mid + 1
            elif target < matrix[row][mid]:
                right = mid - 1
            else: 
                return True

        return False

"""
- Time complexity: O(log(m * n)), where m = len(matrix) and n = len(matrix[0]).
- Space complexity: O(1).
"""