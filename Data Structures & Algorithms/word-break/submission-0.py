class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo={len(s): True}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i>len(s)-1:
                return False
            for w in wordDict:
                if len(s)-i>=len(w) and w==s[i:i+len(w)]:
                    if dfs(i+len(w)):
                        memo[i]=True
                        return True
            memo[i]=False
            return False
        return dfs(0)