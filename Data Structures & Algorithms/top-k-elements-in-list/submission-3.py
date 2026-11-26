class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct = defaultdict(int)
        max_heap, res= [], []
        for num in nums:
            dct[num]+=1
        for key,values in dct.items():
            heapq.heappush(max_heap, [-values, key])
        while k>0:
            res.append(heapq.heappop(max_heap)[1])
            k-=1
        return res
        