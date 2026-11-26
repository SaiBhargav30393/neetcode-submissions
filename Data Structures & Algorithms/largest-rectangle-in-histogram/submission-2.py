class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea= 0
        stck = []

        for i,h in enumerate(heights):
            left = i
            while stck and stck[-1][1]>h:
                idx, v = stck.pop()
                maxArea = max(maxArea, (i-idx)*v)
                left = idx
            stck.append([left, h])
        for s in stck:
            maxArea = max(maxArea, (i+1-s[0])*s[1])
        return maxArea


