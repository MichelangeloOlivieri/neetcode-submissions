class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:

        graph = defaultdict(list)
        for i, [u, v] in enumerate(edges):
            graph[u].append((v, succProb[i]))
            graph[v].append((u, succProb[i]))

        max_prob = [0] * n
        max_prob[start_node] = 1
        max_heap = [(-1, start_node)] # (-probability, node)

        while max_heap:
            p, node = heapq.heappop(max_heap)
            p = -p

            if p < max_prob[node]:
                continue
            if node == end_node:
                return p

            max_prob[node] = p
            for nei, nei_p in graph[node]:
                new_p = p * nei_p
                if new_p > max_prob[nei]:
                    max_prob[nei] = new_p
                    heapq.heappush(max_heap, (-new_p, nei))

        return 0

"""
- Time complexity: O(E * log(E)), where E = len(edges).
- Space complexity: O(E + n).
"""