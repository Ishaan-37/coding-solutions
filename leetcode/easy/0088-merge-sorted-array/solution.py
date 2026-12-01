class Solution(object):
    def merge(self, nums1, m, nums2, n):
        ans = nums1[0:m] + nums2[0:n] 
        nums1 [:] = sorted(ans)