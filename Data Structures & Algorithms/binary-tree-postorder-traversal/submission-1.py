# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        res = []
        
        def dfs(node):
            if not node:
                return

            left = dfs(node.left)
            right = dfs(node.right)
            res.append(node.val)

        dfs(root)
        return res

"""
- Time complexity: O(n), where n = #{nodes}.
- Space complexity: O(n) for the recursion stack and the output result.
"""