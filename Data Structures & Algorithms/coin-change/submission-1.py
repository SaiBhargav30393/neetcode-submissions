class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo={}
        def dfs(r):
            if r<0:
                return float('inf')
            if r==0:
                return 0
            if r in memo:
                return memo[r]
            res=float('inf')
            for c in coins:
                res= min(res,1+dfs(r-c))
            memo[r]=res
            return res
        res = dfs(amount)
        return res if res != float('inf') else -1