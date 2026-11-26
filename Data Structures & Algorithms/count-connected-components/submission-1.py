class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        nVisited= set(i for i in range(n))
        edgeMap=defaultdict(list)
        res=0

        for s,e in edges:
            edgeMap[e].append(s)
            edgeMap[s].append(e)

        def dfs(v):
            if v not in nVisited:
                return
            nVisited.remove(v)
            for c in edgeMap[v]:
                dfs(c)

        while len(nVisited)!=0:
            dfs(next(iter(nVisited)))
            res+=1
        return res