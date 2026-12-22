# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        inorderList = []

        def inorder(root: Optional[TreeNode]):
            if not root:
                return root

            inorder(root.left)
            inorderList.append(root.val)
            inorder(root.right)

        inorder(root)

        if inorderList == sorted(inorderList):
            return True

        return False