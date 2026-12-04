class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:

        m = rows
        n = cols
        total = m * n
        direction = "E"
        res = [[rStart, cStart]]
        curr = [rStart, cStart]
        count = 1
        step = 1

        while count < total:
            if direction == "E":
                i, j = curr

                for dj in range(1, step + 1):
                    new_j = j + dj
                    if 0 <= i <= m - 1 and 0 <= new_j <= n - 1:
                        res.append([i, new_j])
                        count += 1

                curr = [i, j + step]
                direction = "S"
            
            elif direction == "S":
                i, j = curr

                for di in range(1, step + 1):
                    new_i = i + di
                    if 0 <= new_i <= m - 1 and 0 <= j <= n - 1:
                        res.append([new_i, j])
                        count += 1

                curr = [i + step, j]
                direction = "W"
                step += 1

            elif direction == "W":
                i, j = curr

                for dj in range(1, step + 1):
                    new_j = j - dj
                    if 0 <= i <= m - 1 and 0 <= new_j <= n - 1:
                        res.append([i, new_j])
                        count += 1

                curr = [i, j - step]
                direction = "N"

            elif direction == "N":
                i, j = curr

                for di in range(1, step + 1):
                    new_i = i - di
                    if 0 <= new_i <= m - 1 and 0 <= j <= n - 1:
                        res.append([new_i, j])
                        count += 1

                curr = [i - step, j]
                direction = "E"
                step += 1

        return res

"""
- Time complexity: O(m * n), where m = rows and n = cols.
- Space complexity: O(1).
"""
