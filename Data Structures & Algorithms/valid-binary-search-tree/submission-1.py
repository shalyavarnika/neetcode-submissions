# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def isValid(root: Optional[TreeNode], minval, maxval):
            if not root:
                return True
            
            if not root.left and not root.right:
                if minval < root.val < maxval:
                    return True
                return False

            return isValid(root.left, minval, root.val) and isValid(root.right, root.val, maxval)

        return isValid(root, float("-inf"), float("inf"))