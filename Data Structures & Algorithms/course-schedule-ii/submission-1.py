class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_li=defaultdict(list)
        visited, output = set(), []
        for st,en in prerequisites:
            adj_li[st].append(en)
        def dfs(n):
            if n in visited:
                return False
            if n in output:
                return True
            visited.add(n)
            for nei in adj_li[n]:
                if not dfs(nei):
                    return False
            output.append(n)
            visited.remove(n)
            return True
        for c in range(numCourses):
            if not dfs(c):
                return []
        return output