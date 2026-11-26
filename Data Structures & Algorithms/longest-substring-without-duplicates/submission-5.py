class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st,j,res=set(),0,0
        for i in range(len(s)):
            while s[i] in st:
                st.remove(s[j])
                j+=1
            st.add(s[i])
            res=max(res, len(st))
        return res