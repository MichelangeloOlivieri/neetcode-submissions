class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:

        target_count = Counter(target)
        arr_count = Counter(arr)
        return target_count == arr_count

"""
- Time complexity: O(m + n), where m = len(target) and n = len(arr).
- Space complexity: O(m + n).
"""