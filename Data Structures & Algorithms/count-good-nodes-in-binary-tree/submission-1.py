# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res =  0

        def dfs(r, v):
            nonlocal res
            if not r:
                return 
            if r.val>=v:
                res+=1
                v=r.val
            dfs(r.left, v)
            dfs(r.right, v)
        dfs(root, float('-inf'))
        return res