# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res=float('-inf')
        def checkAtTreeLevel(root):
            if not root:
                return 0
            lf=checkAtTreeLevel(root.left)
            rg= checkAtTreeLevel(root.right)
            self.res=max(self.res,max(root.val,root.val+lf+rg,root.val+lf,root.val+rg))
            return root.val+max(0,lf,rg)
        checkAtTreeLevel(root)
        return self.res