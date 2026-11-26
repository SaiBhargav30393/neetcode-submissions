class Trie:
    def __init__(self):
        self.children={}
        self.isWordEnd= False
    def addWord(self,w):
        curr=self
        for ch in w:
            if ch not in curr.children:
                curr.children[ch]=Trie()
            curr=curr.children[ch]
        curr.isWordEnd=True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        R, C = len(board), len(board[0])
        path, res = set(), set()
        root= Trie()
        for word in words:
            root.addWord(word)
        def dfs(i, j, word, node):
            if i<0 or j<0 or i>=R or j>=C or (i,j) in path or board[i][j] not in node.children:
                return False
            path.add((i,j))
            word+=board[i][j]
            node=node.children[board[i][j]]
            if node.isWordEnd:
                res.add(word)
            dfs(i+1,j,word,node)
            dfs(i-1,j,word,node)
            dfs(i,j+1,word,node)
            dfs(i,j-1,word,node)
            path.remove((i,j))
        for i in range(R):
            for j in range(C):
                dfs(i,j,"",root)
        return list(res)