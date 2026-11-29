# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return  *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Python
 **Example 1:** 

```
Input: nums = [3,2,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2

```

 

 **Constraints:** 

- n == nums.length
- 1 <= n <= 5 * 104
- -109 <= nums[i] <= 109
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:**  Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 37 ms (beats 12.23%)  
**Memory:** 13.4 MB (beats 64.49%)  
**Submitted:** 2026-11-29T12:11:25.220Z  

```py
class Solution(object):
    def majorityElement(self, nums):
        n = len(nums)
        from collections import Counter
        count = Counter(nums)
        return max(count, key=count.get)
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)