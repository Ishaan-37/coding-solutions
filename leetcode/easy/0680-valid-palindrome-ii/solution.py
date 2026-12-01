class Solution(object):
    def validPalindrome(self, s):
        left = 0
        right = len(s)-1
        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                skip_left = s[left + 1 : right + 1]
                skip_right = s[ left : right ]
                if skip_left == skip_left[::-1]:
                    return True
                if skip_right == skip_right[::-1]:
                    return True
                return False
        return True