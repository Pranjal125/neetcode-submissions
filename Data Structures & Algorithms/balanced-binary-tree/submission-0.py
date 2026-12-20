# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balance = True

        def depth(node):
            if node is None:
                return 0
            left_depth = depth(node.left)
            right_depth = depth(node.right)
            if abs(left_depth - right_depth ) > 1:
                self.balance = False
            return 1 + max(left_depth, right_depth)
            
        depth(root)
        return self.balance
        