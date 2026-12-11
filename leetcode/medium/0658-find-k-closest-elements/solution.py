class Solution(object):
    def findClosestElements(self, arr, k, x):
        'return sorted(sorted(arr, key=lambda a: abs(a - x))[:k])'
        left = 0
        right = len(arr) - 1
        while right - left + 1 > k:
            left_dist = abs(arr[left] - x)
            right_dist = abs(arr[right] - x)
            if left_dist > right_dist:
                left += 1
            else:
                right -= 1
        return arr[left : right + 1]