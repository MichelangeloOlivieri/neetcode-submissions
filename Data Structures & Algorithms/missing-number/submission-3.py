class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        if not nums:
            return 0

        res = 0
        for n in range(0, len(nums) + 1):
            res = res ^ n
        for n in nums:
            res = res ^ n

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""