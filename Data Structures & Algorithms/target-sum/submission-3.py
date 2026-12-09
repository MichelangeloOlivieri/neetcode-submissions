class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        memo = {}

        def dfs(i, curr):
            if i == len(nums):
                return 1 if curr == target else 0
            if (i, curr) in memo:
                return memo[(i, curr)]

            take = dfs(i + 1, curr + nums[i])
            leave = dfs(i + 1, curr - nums[i])
            memo[(i, curr)] = take + leave
            return memo[(i, curr)]

        return dfs(0, 0)

"""
- Time complexity: O(n * target), where n = len(nums).
- Space complexity: O(n * target).
"""