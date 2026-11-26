# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        qu= deque([root])
        res= []
        while qu:
            level = []
            level_len = len(qu)
            for _ in range(level_len):
                node= qu.popleft()
                level.append(node.val)
                if node.left is not None:
                    qu.append(node.left)
                if node.right is not None:
                    qu.append(node.right)
            res.append(level)
        return res