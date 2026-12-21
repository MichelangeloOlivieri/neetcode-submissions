class Solution:
    def maximumInvitations(self, favorite: List[int]) -> int:
        n = len(favorite)
        in_degree = [0] * n
        for fav in favorite:
            in_degree[fav] += 1

        depth = [1] * n
        queue = deque(i for i in range(n) if in_degree[i] == 0)

        while queue:
            u = queue.popleft()
            v = favorite[u]
            depth[v] = max(depth[v], depth[u] + 1)
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

        longest_cycle = 0
        two_cycle_invitations = 0

        for i in range(n):
            if in_degree[i] == 0:
                continue
            cycle_len = 0
            curr = i
            while in_degree[curr] > 0:
                in_degree[curr] = 0
                cycle_len += 1
                curr = favorite[curr]
            if cycle_len == 2:
                two_cycle_invitations += depth[i] + depth[favorite[i]]
            else:
                longest_cycle = max(longest_cycle, cycle_len)

        return max(longest_cycle, two_cycle_invitations)