# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, count=None):
#         self.val = val
#         self.left = left
#         self.count = count

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        res = 0
        q = deque([(root, 1)])

        while q:
            min_pos = float('inf')
            max_pos = -float('inf')

            for _ in range(len(q)):
                node, pos = q.popleft()
                min_pos = min(pos, min_pos)
                max_pos = max(pos, max_pos)
                if node.left:
                    q.append((node.left, 2 * pos - 1))
                if node.right:
                    q.append((node.right, 2 * pos))

            res = max(res, max_pos - min_pos + 1)

        return res

"""
- Time complexity: O(n), where n = #{nodes}.
- Space complexity: O(n).
"""