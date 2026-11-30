class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        """
        1) nums = [1, 2, 3], k = 2 -> [2, 3]
                      ^  
        nums = [4, 2, 3, 1, 1, 2, 2], k = 4 -> res = [4]
                   ^        ^
        l = 1
        r = 4
        q = deque(2, 1, 1)
        """

        if not len(nums):
            return []

        n = len(nums)
        q = deque()
        res = []
        n = len(nums)
        l = 0

        for r in range(n):
            # monotonously filling the queue (decreasing)
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            # have to stay in the boundaries
            if l > q[0]:
                q.popleft()
            # save the result and advance left pointer for next iteration
            if r + 1 >= k:
                res.append(nums[q[0]])
                l += 1

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(k).
"""