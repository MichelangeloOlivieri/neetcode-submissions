# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:

        res = 0

        def dfs(node, curr):
            nonlocal res
            if not node:
                res += curr
                return

            curr = curr << 1
            curr |= node.val
            if node.left:
                dfs(node.left, curr)
            if node.right:
                dfs(node.right, curr)
            if not node.left and not node.right:
                res += curr

        dfs(root, 0)
        return res

"""
- Time complexity: O(n), where n = #{nodes}.
- Space complexity: O(h), where h = height(tree).
"""