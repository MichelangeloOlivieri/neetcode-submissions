class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:

        r, c = rStart, cStart
        answer = [[r, c]]
        length = 1
        direction = 0
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while len(answer) < rows * cols:
            for _ in range(2):
                dr, dc = dirs[direction % 4]
                
                for _ in range(length):
                    r += dr
                    c += dc
                    if 0 <= r < rows and 0 <= c < cols:
                        answer.append([r, c])
                        if len(answer) == rows * cols:
                            return answer

                direction += 1

            length += 1
            
        return answer

"""
- Time complexity: O(m * n), where m = rows and n = cols.
- Space complexity: O(1).
"""