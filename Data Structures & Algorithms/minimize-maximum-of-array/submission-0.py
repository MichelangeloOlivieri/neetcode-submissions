class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        res = total = nums[0]

        for i in range(1, len(nums)):
            total += nums[i]
            res = max(res, math.ceil(total / (i + 1)))

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""