# Subarray Product Less Than K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an array of integers `nums` and an integer `k`.

Return the number of contiguous subarrays where the  **product**  of all the elements in the  **subarray**  is  **strictly less**  than `k`.

 

Original
Python
 **Example 1:** 

```
Input: nums = [10,5,2,6], k = 100
Output: 8
Explanation: The 8 subarrays that have product less than 100 are:
[10], [5], [2], [6], [10, 5], [5, 2], [2, 6], [5, 2, 6]
Note that [10, 5, 2] is not included as the product of 100 is not strictly less than k.

```

 **Example 2:** 

```
Input: nums = [1,2,3], k = 0
Output: 0

```

 

 **Constraints:** 

- 1 <= nums.length <= 3 * 104
- 1 <= nums[i] <= 1000
- 0 <= k <= 106

## Solution

**Language:** Python  
**Runtime:** 31 ms (beats 81.48%)  
**Memory:** 13.9 MB (beats 44.01%)  
**Submitted:** 2026-12-11T12:24:14.130Z  

```py
class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        if k <= 1:
            return 0
            
        left = 0
        product = 1
        count = 0
        
        for right in range(len(nums)):
            product = product * nums[right]
            
            while product >= k:
                product = product // nums[left]
                left += 1
                
            count += right - left + 1
            
        return count
```

---

[View on LeetCode](https://leetcode.com/problems/subarray-product-less-than-k/)