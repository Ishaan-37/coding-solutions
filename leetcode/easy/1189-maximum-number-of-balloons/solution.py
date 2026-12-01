class Solution(object):
    def maxNumberOfBalloons(self, text):
        from collections import Counter
        word  = "balloon"
        freq_1 = Counter(word)
        freq_2 = Counter(text)
        ans = len(text)
        for i in freq_1:
            possible = freq_2[i] // freq_1[i]
            ans = min(ans, possible)           
        return ans