class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize:
            return False

        freq = Counter(hand)
        min_heap = list(hand)
        heapq.heapify(min_heap)

        while min_heap:
            n = heapq.heappop(min_heap)
            if freq[n]:
                freq[n] -= 1
                for i in range(1, groupSize):
                    if not freq[n + i]:
                        return False
                    freq[n + i] -= 1

        return True

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(n).
"""