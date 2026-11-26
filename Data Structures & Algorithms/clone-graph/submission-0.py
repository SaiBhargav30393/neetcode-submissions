"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        oldToNew= {}
        visited=set()
        def createNodes(node):
            if node in oldToNew:
                return
            copy=Node(node.val)
            oldToNew[node]=copy
            for n in node.neighbors:
                createNodes(n)
        createNodes(node)
        def createdEdges(node):
            if node in visited:
                return
            visited.add(node)
            for n in node.neighbors:
                oldToNew[node].neighbors.append(oldToNew[n])
                createdEdges(n)
            return oldToNew[node]
        return createdEdges(node)