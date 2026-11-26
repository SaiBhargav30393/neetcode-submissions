# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(r , mi, mx):
            if not r:
                return True
            elif r.val<=mi or r.val>=mx:
                return False
            return dfs(r.left, mi, r.val) and dfs(r.right, r.val, mx)
        return dfs(root, float('-inf'), float('inf'))