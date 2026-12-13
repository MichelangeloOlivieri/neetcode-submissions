class Solution:
    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        n = len(s)

        i = 0
        while i < n:
            j = i
            while j < n and s[j] != "#":
                j += 1

            length = int(s[i : j])
            i = j + 1
            string = s[i : i + length]
            res.append(string)
            i += length

        return res

"""
- Time complexity: O(s), where s = #{characters}.
- Space complexity: O(s).
"""