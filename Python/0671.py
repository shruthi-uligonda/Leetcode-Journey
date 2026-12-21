# Second Minimum Node in a Binary Tree

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        if root is None:
            return -1
        min_val = root.val
        ans = float("inf")
        def dfs(node):
            nonlocal ans
            if node is None:
                return 
            if min_val < node.val < ans:
                ans = node.val
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return -1 if ans == float("inf") else ans
