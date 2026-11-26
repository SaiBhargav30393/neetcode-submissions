class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l=0
        hp, res=[], []
        for r in range(len(nums)):
            heapq.heappush(hp, [-nums[r], r])
            while hp[0][1]<l:
                heapq.heappop(hp)
            if r-l+1==k:
                res.append(-hp[0][0])
                l+=1
        return res