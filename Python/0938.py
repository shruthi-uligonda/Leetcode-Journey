# Range Sum

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if root is None:
            return None
        sum_val = 0
        def dfs(node):
            nonlocal sum_val
            if node is None:
                return 
            if low <= node.val <= high:
                sum_val += node.val
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return sum_val
