class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:

        nums.sort()
        r = len(nums) - 1
        res = 0
        mod = 10**9 + 7

        for l in range(len(nums)):
            while l <= r and nums[l] + nums[r] > target:
                r -= 1
            if l > r:
                break
            res += 2**(r - l)

        return res % mod

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(1).
"""