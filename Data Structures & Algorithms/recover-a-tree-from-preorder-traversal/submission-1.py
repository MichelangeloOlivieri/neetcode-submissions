class Solution:
    def recoverFromPreorder(self, traversal: str) -> Optional[TreeNode]:

        n = len(traversal)
        i = 0
        next_depth = 0

        def dfs(depth):
            nonlocal i, next_depth
            if i == n or depth != next_depth:
                return None

            val = 0
            while i < n and traversal[i].isdigit():
                val = val * 10 + int(traversal[i])
                i += 1
            
            count = 0
            while i < n and not traversal[i].isdigit():
                count += 1
                i += 1
            next_depth = count
            
            node = TreeNode(val)
            node.left = dfs(depth + 1)
            node.right = dfs(depth + 1)
            return node

        return dfs(0)

"""
- Time complexity: O(n), where n = len(traversal).
- Space complexity: O(h), where h = height(tree).
"""