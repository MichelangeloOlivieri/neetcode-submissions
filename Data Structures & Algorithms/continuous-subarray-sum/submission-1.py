class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        
        if len(nums) <= 1:
            return False

        # curr - prefix = 0 mod k -> (curr % k) = (prefix % k)

        prefix = {}
        prefix = {0 : -1}
        curr = 0

        for i, n in enumerate(nums):
            curr += n
            mod = curr % k
            if mod in prefix:
                index = prefix[mod]
                if i - index >= 2:
                    return True
            else:
                prefix[mod] = i

        return False

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(k).
"""