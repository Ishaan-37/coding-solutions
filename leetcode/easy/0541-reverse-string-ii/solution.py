class Solution(object):
    def reverseStr(self, s, k):
        rev = ""
        for i in range(0, len(s), 2*k):
            a = s[i:i+k]
            b = s[i+k:i+2*k]
            rev += a[::-1] + b
        return rev