class Solution:
    def rob(self, nums: List[int]) -> int:

        second_to_last = 0
        last = 0

        for n in nums:
            temp = max(n + second_to_last, last)
            second_to_last = last
            last = temp

        return last

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""