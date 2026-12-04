class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        """  
        # multiple of same letter, 
        # dfs, since we want depth, 
        # have a visited set, since same cell may not be used more than once 

        visited = set() 
        row = len(board)
        col = len(board[0])
        words = []
        wordLen = len(word)
        wordCount 

        # words = word.split(), dont need this since words are indexable 

        def dfs(r,c,char, index): 
            if (r,c) is in visited: 
                return 

            visited.append(r,c)

            direction = [[0,1],[1,0],[0,-1],[-1,0]]
            
            for d1, d2 in directions: 
                dr = r + d1 
                dc = c + d2 

                if dr => 0 and dr < row and dc => 0 and dc < col and 
                board[dr][dc] == word[index + 1]: 


                if wordCount == 





        
        
        for r in range(r): 
            for c in range(c): 
                if board[r][c] == word[0] and wordLen > 1: 
                    dfs(r,c,word[0], 0)
                    visited = set()

                    if 

        """

        visited = set()
        row, col = len(board), len(board[0])

        def dfs(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or r >= row or c < 0 or c >= col
                    or (r, c) in visited or board[r][c] != word[i]):
                return False

            visited.add((r, c))
            found = (dfs(r+1, c, i+1) or dfs(r-1, c, i+1) or
                    dfs(r, c+1, i+1) or dfs(r, c-1, i+1))
            visited.remove((r, c))   # backtrack
            return found

        for r in range(row):
            for c in range(col):
                if dfs(r, c, 0):
                    return True
        return False
                        
