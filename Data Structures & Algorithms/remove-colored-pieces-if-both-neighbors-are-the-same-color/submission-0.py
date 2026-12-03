class Solution:
    def winnerOfGame(self, colors: str) -> bool:

        n = len(colors)
        alice = 0

        for i in range(1, n - 1):
            if colors[i - 1] == "A" and colors[i] == "A" and colors[i + 1] == "A":
                alice += 1
            elif colors[i - 1] == "B" and colors[i] == "B" and colors[i + 1] == "B":
                alice -= 1

        return alice > 0

"""
- Time complexity: O(n), where n = len(s).
- Space complexity: O(1).
"""