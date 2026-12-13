from collections import deque

class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:

        n = len(graph)
        color = [0] * n

        for start in range(n):
            if color[start] != 0:
                continue

            color[start] = 1
            q = deque([start])
        
            while q:
                node = q.popleft()
                next_color = -color[node]
                for nei in graph[node]:
                    if color[nei] != 0:
                        if color[nei] == color[node]:
                            return False
                        continue
                    color[nei] = next_color
                    q.append(nei)

        return True
                   
"""
- Time complexity: O(E + V), where E = #{edges} and V = #{nodes}.
- Space complexity: O(V).
"""