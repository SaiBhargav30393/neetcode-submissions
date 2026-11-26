class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st=set()
        res, l=0,0
        for ch in s:
            while ch in st:
                st.remove(s[l])
                l+=1
            st.add(ch)
            res=max(res,len(st))
        return res