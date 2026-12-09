class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for n in hand:
            # reaching beginning of the sequence
            start = n
            while count[start - 1]:
                start -= 1
            # consuming each sequence (one per beginning element)
            while start <= n:
                while count[start]:
                    for i in range(start, start + groupSize):
                        if not count[i]:
                            return False
                        count[i] -= 1
                start += 1
        
        return True

"""
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(n).
"""