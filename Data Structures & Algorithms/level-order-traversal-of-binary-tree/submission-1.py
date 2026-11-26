# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        qu= deque([root])
        res= []
        while qu:
            ln=len(qu)
            re=[]
            for _ in range(ln):
                rt = qu.popleft()
                re.append(rt.val)
                if rt.left:
                    qu.append(rt.left)
                if rt.right:
                    qu.append(rt.right)
            res.append(re)
        return res