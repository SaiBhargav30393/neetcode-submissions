# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res= []
        def dfs(r):
            if not r:
                return
            if dfs(r.left):
                return True
            res.append(r.val)
            if len(res)==k:
                return True
            if dfs(r.right):
                return True
        dfs(root)
        return res.pop()