class Solution(object):
    def countNegatives(self, grid):
        ans = []
        for row in grid:
            for num in row:
                if num < 0:
                    ans.append(num)
        return len(ans)