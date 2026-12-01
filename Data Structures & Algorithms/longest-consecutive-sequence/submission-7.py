class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set()
        for n in nums:
            seen.add(n)

        res = -float('inf')

        for n in nums:
            if n - 1 not in seen:
                count = 0
                while n in seen:
                    count += 1
                    n += 1
                res = max(res, count)

        return res if res != -float('inf') else 0

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(n).
"""