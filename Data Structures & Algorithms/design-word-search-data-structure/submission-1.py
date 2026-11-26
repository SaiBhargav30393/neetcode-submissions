class WordDictionary:

    def __init__(self):
        self.children={}
        self.endOfWord=False

    def addWord(self, word: str) -> None:
        curr=self
        for ch in word:
            if ch not in curr.children:
                curr.children[ch]=WordDictionary()
            curr=curr.children[ch]
        curr.endOfWord=True

    def search(self, word: str) -> bool:
        def dfs(j, node):
            curr=node
            for i in range(j,len(word)):
                ch=word[i]
                if ch=='.':
                    for child in curr.children.values():
                        if dfs(i+1,child):
                            return True
                    return False
                else:
                    if ch not in curr.children:
                        return False
                    curr=curr.children[ch]
            return curr.endOfWord
        return dfs(0,self)
        
