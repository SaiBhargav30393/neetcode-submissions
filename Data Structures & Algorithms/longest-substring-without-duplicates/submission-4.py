class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st, res, j = set(), 0 , 0
        for ch in s:
            while ch in st:
                st.remove(s[j])
                j+=1
            st.add(ch)
            res=max(res,len(st))
        return res