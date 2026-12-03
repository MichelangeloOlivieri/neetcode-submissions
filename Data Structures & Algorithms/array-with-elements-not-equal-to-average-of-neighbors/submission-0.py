class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:

        if not nums:
            return []

        nums.sort()
        n = len(nums)

        for i in range(1, n - 1):
            if nums[i] - nums[i - 1] == nums[i + 1] - nums[i]:
                nums[i - 1], nums[i] = nums[i], nums[i - 1]

        return nums

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(n) for TimSort.
"""