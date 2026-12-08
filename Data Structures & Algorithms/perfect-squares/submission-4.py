class Solution:
    def numSquares(self, n: int) -> int:
        
        q = deque([0])
        seen = set([0])
        res = 0

        while q:
            res += 1
            for _ in range(len(q)):
                curr = q.popleft()
                for j in range(1, n + 1):
                    square = j * j
                    foll = curr + square
                    if foll == n:
                        return res
                    if foll > n:
                        break
                    if foll not in seen:
                        seen.add(foll)
                        q.append(foll)
                    
        return -1

"""
- Time complexity: O(n**(3/2)).
- Space complexity: O(n).
"""