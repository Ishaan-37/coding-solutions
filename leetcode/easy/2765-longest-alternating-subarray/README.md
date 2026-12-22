# Longest Alternating Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a  **0-indexed**  integer array `nums`. A subarray `s` of length `m` is called  **alternating**  if:

- m is greater than 1.
- s1 = s0 + 1.
- The 0-indexed subarray s looks like [s0, s1, s0, s1,...,s(m-1) % 2]. In other words, s1 - s0 = 1, s2 - s1 = -1, s3 - s2 = 1, s4 - s3 = -1, and so on up to s[m - 1] - s[m - 2] = (-1)m.

Return  *the maximum length of all  **alternating**  subarrays present in* `nums`  *or* `-1` *if no such subarray exists**.* 

A subarray is a contiguous  **non-empty**  sequence of elements within an array.

 

Original
Python
 **Example 1:** 

 **Input:**  nums = [2,3,4,3,4]

 **Output:**  4

 **Explanation:** 

The alternating subarrays are `[2, 3]`, `[3,4]`, `[3,4,3]`, and `[3,4,3,4]`. The longest of these is `[3,4,3,4]`, which is of length 4.

 **Example 2:** 

 **Input:**  nums = [4,5,6]

 **Output:**  2

 **Explanation:** 

`[4,5]` and `[5,6]` are the only two alternating subarrays. They are both of length 2.

 

 **Constraints:** 

- 2 <= nums.length <= 100
- 1 <= nums[i] <= 104

## Solution

**Language:** Python  
**Runtime:** 13 ms (beats 66.67%)  
**Memory:** 12.2 MB (beats 47.06%)  
**Submitted:** 2026-12-22T10:07:52.127Z  

```py
class Solution(object):
    def alternatingSubarray(self, nums):
        left = 0
        ans = -1       
        for right in range(1, len(nums)):
            # 1. Check karo kya current window alternating continue kar rahi hai
            if right - left == 1:
                if nums[right] - nums[right - 1] == 1:
                    ans = max(ans, 2)
                else:
                    left = right
            elif nums[right] == nums[right - 2]:
                # Pattern match hua -> window expand rehne do
                ans = max(ans, right - left + 1)
            else:
                # Pattern toot gaya -> left ko reset karo
                if nums[right] - nums[right - 1] == 1:
                    left = right - 1
                    ans = max(ans, 2)
                else:
                    left = right  
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-alternating-subarray/)