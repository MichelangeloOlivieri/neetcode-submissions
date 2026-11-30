class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        """
        1) nums = [1, 2, 3], k = 2 -> [2, 3]
                      ^  
        nums = [4, 2, 3, 1, 1, 2, 2], k = 4 -> [4, 3]
                            ^  
        """

        if not len(nums):
            return []

        max_heap = []
        valid = set()
        res = []
        n = len(nums)
        l = 0

        for r, n in enumerate(nums):
            valid.add(r)
            heapq.heappush(max_heap, (-n, r))
            if r - l + 1 == k:
                while max_heap[0][1] not in valid:
                    heapq.heappop(max_heap)
                res.append(-max_heap[0][0])
                valid.remove(l)
                l += 1          

        return res