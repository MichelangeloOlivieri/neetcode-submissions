class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: List[int], profit: List[int]) -> int:

        MOD = 10**9 + 7
        m = len(group)
        memo = {}

        def dfs(i, people, curr_profit):
            if people > n:
                return 0
            if i == m:
                return 1 if curr_profit >= minProfit else 0
            state = (i, people, curr_profit)
            if state in memo:
                return memo[state]

            take = dfs(i + 1, people + group[i], min(minProfit, curr_profit + profit[i]))
            leave = dfs(i + 1, people, curr_profit)

            memo[state] = (take + leave) % MOD
            return memo[state]

        return dfs(0, 0, 0) % MOD

"""
- Time complexity: O(m * n * minProfit).
- Space complexity: O(m * n * minProfit).
"""