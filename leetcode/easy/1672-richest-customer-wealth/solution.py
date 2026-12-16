class Solution(object):
    def maximumWealth(self, accounts):
        row = len(accounts)
        ans = 0
        for i in range(row):
            ans = max(ans, sum(accounts[i]))
        return ans