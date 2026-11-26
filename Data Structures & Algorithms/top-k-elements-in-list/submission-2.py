class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct = defaultdict(int)
        li = [[] for _ in range(len(nums) + 1)]
        res = []

        for num in nums:
            dct[num] += 1

        for num, freq in dct.items():
            li[freq].append(num)

        for i in range(len(li) - 1, 0, -1):
            for num in li[i]:
                res.append(num)

                if len(res) == k:
                    return res