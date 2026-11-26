class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        connections = defaultdict(list)
        visited=set()

        for st,ed in prerequisites:
            connections[st].append(ed)
        
        def dfs(course, visited):
            if course in visited:
                return False
            if connections[course]==[]:
                return True
            visited.add(course)
            for c in connections[course]:
                if not dfs(c, visited):
                    return False
            connections[course]=[]
            visited.remove(course)
            return True

        for course in range(numCourses):
            if not dfs(course, visited):
                return False
        return True
