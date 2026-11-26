class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_li=defaultdict(list)
        dfs_path,visited, output = set(),set(),[]
        for st,en in prerequisites:
            adj_li[st].append(en)
        def dfs(n):
            if n in dfs_path:
                return False
            if n in visited:
                return True
            dfs_path.add(n)
            for nei in adj_li[n]:
                if not dfs(nei):
                    return False
            output.append(n)
            visited.add(n)
            dfs_path.remove(n)
            return True
        for c in range(numCourses):
            if not dfs(c):
                return []
        return output