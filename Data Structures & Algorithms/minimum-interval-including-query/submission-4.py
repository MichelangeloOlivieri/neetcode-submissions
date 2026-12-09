class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        intervals.sort()
        queries = [(q, i) for i, q in enumerate(queries)]
        queries.sort()

        min_heap = []
        res = [-1] * len(queries)
        j = 0

        for q, i in queries:
            # remove expired intervals
            while min_heap and min_heap[0][1] < q:
                _, _ = heapq.heappop(min_heap)
            # insert all valid intervals
            while j < len(intervals) and intervals[j][0] <= q:
                start, end = intervals[j]
                if q <= end:
                    heapq.heappush(min_heap, (end - start + 1, end))
                j += 1
            # extract the smallest
            if min_heap:
                length, _ = min_heap[0]
                res[i] = length

        return res

"""
- Time complexity: O(m * log(m) + n * log(n)), where m = len(intervals) and n = len(queries).
- Space complexity: O(m + n).
"""      