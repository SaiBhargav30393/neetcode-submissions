import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct=defaultdict(int)
        heap, res=[], []
        for num in nums:
            dct[num]+=1
        for key, values in dct.items():
            heapq.heappush(heap,[-values, key])
        for i in range(0,k):
            res.append(heap[0][1])
            heapq.heappop(heap)
            heapq.heapify(heap)

        return res
        