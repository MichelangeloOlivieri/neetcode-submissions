class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        if not nums:
            return []

        n = len(nums)

        left = [1] * n
        for i in range(1, n):
            left[i] = nums[i - 1] * left[i - 1]
        
        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = nums[i + 1] * right[i + 1]

        res = [1] * n
        for i in range(n):
            res[i] = left[i] * right[i]

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(n).
"""