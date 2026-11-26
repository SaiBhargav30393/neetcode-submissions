# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxArea = 0
        def dfs(root):
            nonlocal maxArea
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            maxArea=max(maxArea, left+right)
            return 1+max(left, right)
        dfs(root)
        return maxArea
            
        