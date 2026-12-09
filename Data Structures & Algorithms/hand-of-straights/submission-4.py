class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        freq = {}
        for card in hand:
            freq[card] = freq.get(card, 0) + 1

        min_heap = list(hand)
        heapq.heapify(min_heap)
        
        while min_heap:
            n = heapq.heappop(min_heap)
            if freq.get(n, 0) == 0:
                continue
            freq[n] -= 1
            for _ in range(groupSize - 1):
                n += 1
                if freq.get(n, 0) == 0:
                    return False
                freq[n] -= 1

        return True

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(n).
"""