# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def recoverFromPreorder(self, traversal: str) -> Optional[TreeNode]:
        n = len(traversal)
        i = 0
        next_depth = 0

        def dfs(depth):
            nonlocal i, next_depth
            if i >= n or next_depth != depth:
                return None

            val = 0
            while i < n and traversal[i] != "-":
                val = val * 10 + (ord(traversal[i]) - ord("0"))
                i += 1

            dashes = 0
            while i < n and traversal[i] == "-":
                dashes += 1
                i += 1
            next_depth = dashes

            node = TreeNode(val)
            node.left = dfs(depth + 1)
            node.right = dfs(depth + 1)
            return node

        return dfs(0)

"""
- Time complexity: O(n), where n = len(traversal).
- Space complexity: O(h), where h = height(tree).
"""