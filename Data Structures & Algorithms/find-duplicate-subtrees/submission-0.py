class Solution:
    def findDuplicateSubtrees(self, root: Optional[TreeNode]) -> List[Optional[TreeNode]]:
        subtrees = {}
        count = defaultdict(int)
        res = []

        def dfs(node):
            if not node:
                return 0

            sig = (node.val, dfs(node.left), dfs(node.right))
            if sig not in subtrees:
                subtrees[sig] = len(subtrees) + 1

            uid = subtrees[sig]
            count[uid] += 1
            if count[uid] == 2:
                res.append(node)

            return uid

        dfs(root)
        return res

"""
- Time complexity: O(n), where n = #{nodes}.
- Space complexity: O(n).
"""