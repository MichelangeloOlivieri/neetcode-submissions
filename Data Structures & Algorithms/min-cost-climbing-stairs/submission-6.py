class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        second_to_last = 0
        last = 0

        for n in cost:
            temp = n + min(second_to_last, last)
            second_to_last = last
            last = temp

        return min(last, second_to_last)

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""