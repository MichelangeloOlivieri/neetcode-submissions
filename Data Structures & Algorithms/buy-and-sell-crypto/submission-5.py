class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        l = 0
        res = -float('inf')
        
        for r in range(len(prices)):
            if prices[r] >= prices[l]:
                res = max(res, prices[r] - prices[l])
            else:
                l = r

        return res

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(1).
"""