class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        li = []
        maxArea= 0
        for i in range(len(heights)):
            left=i
            while li and li[-1][1]>=heights[i]:
                idx, v = li.pop()
                maxArea = max(maxArea, (i-idx)*v)
                left=idx
            li.append([left, heights[i]])
        for idx ,v in li:
            maxArea = max(maxArea, (len(heights)-idx)*v)
        return maxArea