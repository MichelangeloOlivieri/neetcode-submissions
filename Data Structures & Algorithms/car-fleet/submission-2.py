class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = sorted(zip(position, speed), reverse=True)
        stack = [] # (arrival_time)

        for p, s in cars:
            time = (target - p) / s
            if not stack or stack[-1] < time:
                stack.append(time)

        return len(stack)

"""
- Time complexity: O(n * log(n)), where n = len(position).
- Space complexity: O(n).
"""