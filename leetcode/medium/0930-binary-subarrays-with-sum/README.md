# Binary Subarrays With Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a binary array `nums` and an integer `goal`, return  *the number of non-empty  **subarrays**  with a sum*  `goal`.

A  **subarray**  is a contiguous part of the array.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,0,1,0,1], goal = 2
Output: 4
Explanation: The 4 subarrays are bolded and underlined below:
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]

```

 **Example 2:** 

```
Input: nums = [0,0,0,0,0], goal = 0
Output: 15

```

 

 **Constraints:** 

- 1 <= nums.length <= 3 * 104
- nums[i] is either 0 or 1.
- 0 <= goal <= nums.length

## Solution

**Language:** Python  
**Runtime:** 41 ms (beats 41.26%)  
**Memory:** 13.6 MB (beats 71.12%)  
**Submitted:** 2026-12-14T09:51:34.258Z  

```py
class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        def atMost(k):
            if k<0:
                return 0
            left = 0
            window_sum = 0
            ans = 0
            for right in range(len(nums)):
                window_sum += nums[right]
                while window_sum > k:
                    window_sum -= nums[left]
                    left += 1
                ans += right - left+1
            return ans
        return atMost(goal) - atMost(goal-1)
```

---

[View on LeetCode](https://leetcode.com/problems/binary-subarrays-with-sum/)