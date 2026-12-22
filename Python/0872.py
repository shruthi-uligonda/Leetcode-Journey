# Leaf - Similar

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        res1, res2 = [], []

        def dfs(node: TreeNode | None, leaves: list[int]):
            if not node:
                return 
            if not node.left and not node.right:
                leaves.append(node.val)
                return
            
            dfs(node.left, leaves)
            dfs(node.right, leaves)
        dfs(root1, res1)
        dfs(root2, res2)
        return res1 == res2
