class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        resLen = len(A)+len(B)
        if len(A)>len(B):
            A, B= B, A
        l, r = 0, len(A)-1
        while True:
            m= (l+r)//2
            n= (resLen//2)-m-2
            ALeft = A[m] if m>=0 else float("-inf")
            ARight = A[m+1] if m+1<=len(A)-1 else float("inf")
            BLeft = B[n] if n>=0 else float("-inf")
            BRight = B[n+1] if n+1<=len(B)-1 else float("inf")
            if ALeft <= BRight and BLeft <= ARight:
                if resLen%2!=0:
                    return min(ARight, BRight)
                return (min(ARight, BRight)+max(ALeft, BLeft))/2
            if ALeft > BRight:
                r=m-1
            else:
                l=m+1