class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize:
            return False

        freq = Counter(hand)
        q = deque()
        open_groups, last = 0, -1

        for n in sorted(freq):
            if open_groups > freq[n] or open_groups > 0 and n > last + 1:
                return False

            q.append(freq[n] - open_groups)
            open_groups = freq[n]
            last = n

            if len(q) == groupSize:
                open_groups -= q.popleft()

        return open_groups == 0

"""
- Time complexity: O(n * log(n)), where n = len(nums).
- Space complexity: O(n).
"""