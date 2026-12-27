class Solution(object):
    def countNegatives(self, grid):
        ans = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] < 0:
                    ans.append(grid[i][j]) 
        return len(ans)