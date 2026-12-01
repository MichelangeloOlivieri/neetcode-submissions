class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        
        l = 0
        n = len(nums)

        if k > n:
            return 0

        maximum = max(nums)
        count = 0
        res = 0

        for r in range(n):
            if nums[r] == maximum:
                count += 1
            while count == k:
                res += n - r
                if nums[l] == maximum:
                    count -= 1
                l += 1

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""