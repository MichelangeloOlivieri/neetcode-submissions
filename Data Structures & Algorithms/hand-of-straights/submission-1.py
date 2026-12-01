class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False

        count = {}
        for n in hand:
            count[n] = count.get(n, 0) + 1

        min_heap = list(count.keys())
        heapq.heapify(min_heap)

        while min_heap:
            first = min_heap[0]
            for n in range(first, first + groupSize):
                if n not in count:
                    return False
                count[n] -= 1
                if count[n] == 0:
                    if n != min_heap[0]:
                        return False
                    heapq.heappop(min_heap)

        return True

"""
- Time complexity: O(n * log(n)), where n = len(hand).
- Space complexity: O(n).
"""