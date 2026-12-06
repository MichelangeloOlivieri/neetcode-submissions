class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:

        nums.sort()
        res = 0
        mod = 10**9 + 7
        n = len(nums)
        r = n - 1

        for l in range(n):
            while l <= r and nums[l] + nums[r] > target:
                r -= 1
            if l <= r:
                res += pow(2, r - l, mod)
                res %= mod

        return res

"""
- Time complexity: O(n * log(n)).
- Space complexity: O(1).
"""