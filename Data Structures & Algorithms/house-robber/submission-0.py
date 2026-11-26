class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        def dfs(n):
            if n>=len(nums):
                return 0
            if n in memo:
                return memo[n]
            rob= nums[n]+dfs(n+2)
            skip = dfs(n+1)
            memo[n]=max(rob,skip)
            return memo[n]
        return dfs(0)