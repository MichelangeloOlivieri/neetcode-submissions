class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize:
            return False

        freq = Counter(hand)
        hand.sort()

        for n in hand:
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