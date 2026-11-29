class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        from collections import Counter
        return not (Counter(ransomNote) - Counter(magazine))