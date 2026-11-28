class Solution(object):
    def nextGreaterElements(self, nums):
        # 1. Input: nums list function ke parameter mein pehle se mili hai
        # 2. Variables: array size 'n', default '-1' wali 'ans' list, aur khaali stack 'st'
        n = len(nums)
        ans = [-1] * n   # Shuru mein sabka answer -1 maan lo (Section 9.3)
        st = []          # Stack jisme un elements ke indexes rahenge jinka answer baaki hai (Section 6.12)
        
        # 3. Loop/Logic: circular array ke liye 2*n baar loop chalao
        for i in range(2 * n):
            idx = i % n  # Remainder (%) se asli index (0 se n-1) nikaalo (Section 2.F)
            
            # Jab tak stack khaali na ho aur current number stack ke top wale number se bada ho
            while st and nums[idx] > nums[st[-1]]:
                prev_idx = st.pop()      # Stack ke top se purana index nikalo (Section 6.12)
                ans[prev_idx] = nums[idx] # Uska next greater number mil gaya, ans mein daalo
            
            # Sirf pehle chakkar (i < n) mein hi naye indexes stack mein daalo
            if i < n:
                st.append(idx)           # Stack mein current index daalo (Section 6.12)
                
        # 4. Output: final answer list return karo (Section 9.9)
        return ans