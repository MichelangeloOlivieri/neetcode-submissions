class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:

        n = len(arr)
        arr.sort()
        min_diff = float('inf')

        for i in range(1, n):
            min_diff = min(min_diff, arr[i] - arr[i - 1])

        res = []

        for i in range(1, n):
            if arr[i] - arr[i - 1] == min_diff:
                res.append([arr[i - 1], arr[i]])

        return res

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(n) for TimSort and output result.
"""