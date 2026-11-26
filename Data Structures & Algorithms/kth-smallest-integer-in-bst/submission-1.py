# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    res= []
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.res = []
        self.traverseTree(root)
        return self.res[k-1]
    def traverseTree(self, root):
        if not root:
            return
        self.traverseTree(root.left)
        self.res.append(root.val)
        self.traverseTree(root.right)
    