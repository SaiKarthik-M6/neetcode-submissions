class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        # time complexity: O(r * c)

        row = len(grid)
        col = len(grid[0])
        count = 0 

        def dfs(r,c): 
            grid[r][c] = "0"

            directions = [[0,1],[0,-1],[1,0],[-1,0]]

            for d1, d2 in directions: 
                r1 = r + d1
                c1 = c + d2 

                if r1 >= 0 and r1 < len(grid) and c1 >= 0 and c1 < len(grid[0]): 
                    if grid[r1][c1] == "1": 
                        dfs(r1,c1)

            return 


        for r in range(row): 
            for c in range(col): 
                if grid[r][c] == "1": 
                    dfs(r,c)
                    count += 1 
                else: 
                    continue 

        return count
        

