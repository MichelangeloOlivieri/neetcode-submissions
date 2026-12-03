class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        
        # it sufficies to produce a turbulent array!
        increase = nums[0] < nums[1]

        for i in range(1, len(nums) - 1):
            if ((increase and nums[i] < nums[i + 1]) or
                (not increase and nums[i] > nums[i + 1])
            ):
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
            increase = not increase

        return nums

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""