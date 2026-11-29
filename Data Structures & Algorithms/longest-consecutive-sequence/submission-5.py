class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
        
        seen = set()
        for n in nums:
            seen.add(n)

        res = 1

        for n in nums:
            if n - 1 not in seen:
                count = 0
                while n in seen:
                    count += 1
                    n += 1
                res = max(res, count)

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(n).
"""