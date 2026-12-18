# Count Complete Tree Nodes

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        def depth(node, go_left):
            h = 0
            while node is not None:
                h += 1
                node = node.left if go_left else node.right
            return h

        left_h = depth(root, True)
        right_h = depth(root, False)

        if left_h == right_h:
            return (2 ** left_h) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
