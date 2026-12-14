# Count Number of Nice Subarrays

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers `nums` and an integer `k`. A continuous subarray is called  **nice**  if there are `k` odd numbers on it.

Return  *the number of  **nice**  sub-arrays*.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,1,2,1,1], k = 3
Output: 2
Explanation: The only sub-arrays with 3 odd numbers are [1,1,2,1] and [1,2,1,1].

```

 **Example 2:** 

```
Input: nums = [2,4,6], k = 1
Output: 0
Explanation: There are no odd numbers in the array.

```

 **Example 3:** 

```
Input: nums = [2,2,2,1,2,2,1,2,2,2], k = 2
Output: 16

```

 

 **Constraints:** 

- 1 <= nums.length <= 50000
- 1 <= nums[i] <= 10^5
- 1 <= k <= nums.length

## Solution

**Language:** Python  
**Runtime:** 163 ms (beats 30.31%)  
**Memory:** 16.2 MB (beats 70.25%)  
**Submitted:** 2026-12-14T05:26:03.378Z  

```py
class Solution(object):
    def numberOfSubarrays(self, nums, k):
        def atMost(k): 
            left = 0
            odd_count = 0
            ans = 0
            for right in range(len(nums)):
                if nums[right] % 2 == 1:
                    odd_count += 1
                while odd_count > k:
                    if nums[left] % 2 == 1:
                        odd_count -= 1
                    left += 1
                ans += right - left + 1
            return ans
        return atMost(k) - atMost(k-1)
```

---

[View on LeetCode](https://leetcode.com/problems/count-number-of-nice-subarrays/)