# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')
        def dfs(r):
            nonlocal res
            if not r:
                return 0
            lval = dfs(r.left)
            rval= dfs(r.right)
            res = max(res, max(r.val,r.val+lval+rval, r.val+lval, r.val+rval))
            return r.val+max(lval,rval,0)
        dfs(root)
        return res