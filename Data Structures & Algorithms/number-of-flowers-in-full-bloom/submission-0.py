class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:

        """
        1) values = [[2, 1], [4, 2], [5, 1], [7, 1], [8, 0]]
        people = [1, 4, 6, 7]

        changes = [[2, 1], [5, -1], [4, 1], [7, -1], [7, 1], [8, -1]]
        -> changes = [[2, 1], [4, 1], [5, -1], [7, -1], [7, 1], [8, -1]]
        flowers = [[2, 100], [3, 5]]

        - create an array of changes +1/-1, sort it, construct array of values at every time, binary search the greatest value less than or equal to existing value
        """


        """
        flowers = [[2,4],[4,6],[7,7]], people = [1,4,6,7]

        changes = [[2, 1], [5, -1], [4, 1], [7, -1], [7, 1], [8, -1]]
        changes = [[2, 1], [4, 1], [5, -1], [7, -1], [7, 1], [8, -1]]
                                                               ^
        values = [[2, 1], [4, 2], [5, 1], [7, 1], [8, 0]]
        timestamp, val = 8, -1
        curr = 0
        """

        changes = []
        for start, end in flowers:
            changes.append([start, 1])
            changes.append([end + 1, -1])

        changes.sort()

        values = []
        curr = 0
        i = 0
        while i < len(changes):
            timestamp, val = changes[i]
            curr += val
            i += 1
            while i < len(changes) and changes[i][0] == timestamp:
                _, val = changes[i]
                curr += val
                i += 1
            values.append([timestamp, curr])

        """
        values = [[2, 1], [4, 2], [5, 1], [7, 1], [8, 0]]
                                             ^
        people = [1, 4, 6, 7]
                        ^
        res = [0, 2]
        l = 3, r = 2
        """

        res = []

        for target in people:
            l = 0
            r = len(values) - 1

            while l <= r:
                mid = (l + r) // 2
                timestamp = values[mid][0]
                if timestamp == target:
                    res.append(values[mid][1])
                    break
                elif timestamp > target:
                    r = mid - 1
                else:
                    l = mid + 1

            if r < 0 or l >= len(values):
                res.append(0)
            elif r < l:
                res.append(values[r][1])

        return res
    
"""
- Time complexity: O((m + n) * log(m)), where m = len(flowers) and n = len(people).
- Space complexity: O(m).
"""