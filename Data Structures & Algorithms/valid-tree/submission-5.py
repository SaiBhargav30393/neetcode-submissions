class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return True
        connections= defaultdict(list)
        visited=set()
        for s, e in edges:
            connections[s].append(e)
            connections[e].append(s)
        def dfs(node, visited, parent):
            if node in visited:
                return False
            if connections[node]==[]:
                return True
            visited.add(node)
            for c in connections[node]:
                if c==parent: 
                    continue
                if not dfs(c, visited, node):
                    return False
            connections[node]=[]
            return True

        if not dfs(0, visited,-1) or len(visited)!=n:
                return False
        return True