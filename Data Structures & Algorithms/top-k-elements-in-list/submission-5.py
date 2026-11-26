class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct=defaultdict(int)
        h, res=[], []
        for num in nums:
            dct[num]+=1
        for ky,v in dct.items():
            heapq.heappush(h, (-v,ky))
        while k>0:
            res.append(heapq.heappop(h)[1])
            k-=1
        return res

