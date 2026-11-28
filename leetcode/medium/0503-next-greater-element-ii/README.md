# Next Greater Element II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a circular integer array `nums` (i.e., the next element of `nums[nums.length - 1]` is `nums[0]`), return  *the  **next greater number**  for every element in*  `nums`.

The  **next greater number**  of a number `x` is the first greater number to its traversing-order next in the array, which means you could search circularly to find its next greater number. If it doesn't exist, return `-1` for this number.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,2,1]
Output: [2,-1,2]
Explanation: The first 1's next greater number is 2; 
The number 2 can't find next greater number. 
The second 1's next greater number needs to search circularly, which is also 2.

```

 **Example 2:** 

```
Input: nums = [1,2,3,4,3]
Output: [2,3,4,-1,4]

```

 

 **Constraints:** 

- 1 <= nums.length <= 104
- -109 <= nums[i] <= 109

## Solution

**Language:** Python  
**Runtime:** 28 ms (beats 88.07%)  
**Memory:** 14.4 MB (beats 16.52%)  
**Submitted:** 2026-11-28T16:10:56.177Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/next-greater-element-ii/)