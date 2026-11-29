class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        from collections import Counter
        a = Counter(ransomNote)
        b = Counter(magazine)
        for ch in a:
            if a[ch] > b[ch]:      
                return False
        return True