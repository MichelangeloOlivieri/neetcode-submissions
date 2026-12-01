class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] == 9:
                digits[i] = 0
            else:
                digits[i] += 1
                return digits
                
        return [1] + digits
        
"""
- Time complexity: O(n), where n = len(digits).
- Space complexity: O(1).
"""