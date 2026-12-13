# Contains Duplicate II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums` and an integer `k`, return `true`  *if there are two  **distinct indices*** `i` *and* `j` *in the array such that* `nums[i] == nums[j]` *and* `abs(i - j) <= k`.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,2,3,1], k = 3
Output: true

```

 **Example 2:** 

```
Input: nums = [1,0,1,1], k = 1
Output: true

```

 **Example 3:** 

```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false

```

 

 **Constraints:** 

- 1 <= nums.length <= 105
- -109 <= nums[i] <= 109
- 0 <= k <= 105

## Solution

**Language:** Python  
**Runtime:** 97 ms (beats 15.90%)  
**Memory:** 26.2 MB (beats 93.36%)  
**Submitted:** 2026-12-13T09:37:03.722Z  

```py
class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        left = 0 
        window = set()
        for right in range(len(nums)):
            if right -left > k:
                window.remove(nums[left])
                left += 1
            if nums[right] in window:
                return True
            window.add(nums[right])
        return False
```

---

[View on LeetCode](https://leetcode.com/problems/contains-duplicate-ii/)