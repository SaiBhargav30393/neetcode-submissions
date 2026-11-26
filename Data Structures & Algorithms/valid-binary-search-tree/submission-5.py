# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        lb=float('-inf')
        rb=float('inf')
        def checkNode(node, lb,rb):
            if not node:
                return True
            if node.val<=lb or node.val>=rb:
                return False
            return checkNode(node.left,lb,node.val) and checkNode(node.right,node.val,rb)
        return checkNode(root,lb,rb)