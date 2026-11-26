class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        res, path, visited= [], set(), set()
        for word in words:
            for c in word:
                adj[c] = set()
        for w in range(len(words)-1):
            w1, w2=words[w], words[w+1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for i in range(min(len(w1),len(w2))):
                if w1[i]!=w2[i]:
                    adj[w1[i]].add(w2[i])
                    break
        def dfs(node):
            if node in path:
                return False
            if node in visited:
                return True
            path.add(node)
            for nei in adj[node]:
                if not dfs(nei):
                    return False
            visited.add(node)
            res.append(node)
            path.remove(node)
            return True
        
        for node in adj.keys():
            if not dfs(node):
                return ""
        return "".join(res[::-1])
