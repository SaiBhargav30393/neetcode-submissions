# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(p, q):
            if p is None and q is None:
                return True
            if (p and q is None) or (q and p is None) or p.val!=q.val:
                return False
            if not dfs(p.left, q.left):
                return False

            return dfs(p.right, q.right)
            
        return dfs(p,q)