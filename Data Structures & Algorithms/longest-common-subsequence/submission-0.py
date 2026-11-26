class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        adj_mat= [[0 for j in range(len(text1)+1)] for i in range(len(text2)+1)]
        for i in range(len(text2)-1,-1,-1):
            for j in range(len(text1)-1,-1,-1):
                if text2[i]==text1[j]:
                    adj_mat[i][j]=1+adj_mat[i+1][j+1]
                    continue
                adj_mat[i][j]=max(adj_mat[i+1][j],adj_mat[i][j+1])
                
        return adj_mat[0][0]