class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:

        n = len(nums)
        nums.sort()

        def isValid(threshold):
            nonlocal n
            count = 0
            i = 1
            while i < n:
                if abs(nums[i] - nums[i - 1]) <= threshold:
                    count += 1
                    i += 1
                i += 1
            return count >= p
        
        l = 0
        r = nums[n - 1] - nums[0]
        res = r

        while l <= r:
            mid = (l + r) // 2
            if isValid(mid):
                res = mid
                r = mid - 1
            else:
                l = mid + 1
            
        return res

"""
- Time complexity: O(n * (log(D) + log(n))), where n = len(nums) and D = max(nums) - min(nums).
- Space complexity: O(n) for TimSort.
"""