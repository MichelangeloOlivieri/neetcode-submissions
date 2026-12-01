class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        
        if not spaces:
            return s

        m = len(s)
        n = len(spaces)
        index = 0
        res = []

        for i in range(m):
            if index < n and i == spaces[index]:
                res.append(" ")
                index += 1
            res.append(s[i])

        return "".join(res)

"""
- Time complexity: O(m), where m = len(s).
- Space complexity: O(m) for the output result.
"""