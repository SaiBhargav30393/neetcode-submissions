class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets= [[] for _ in range(len(nums)+1)]
        res=[]
        dct= defaultdict(int)
        for num in nums:
            dct[num]+=1
        for key,value in dct.items():
            buckets[value].append(key)
        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                res.append(num)
                if len(res)==k:
                    return res