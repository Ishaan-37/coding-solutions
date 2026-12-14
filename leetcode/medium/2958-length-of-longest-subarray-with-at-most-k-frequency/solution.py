class Solution(object):
    def maxSubarrayLength(self, nums, k):
        left = 0
        window = {}
        ans = 0       
        for right in range(len(nums)):
            # 1. Naye element ki frequency badhao
            window[nums[right]] = window.get(nums[right], 0) + 1
            # 2. Agar kisi element ki frequency k se zyada ho jaye, toh left se shrink karo
            while window[nums[right]] > k:
                window[nums[left]] -= 1
                left += 1                
            # 3. Valid window ki sabse badi length save karo
            ans = max(ans, right - left + 1)            
        return ans