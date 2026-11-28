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
**Runtime:** 30 ms (beats 80.04%)  
**Memory:** 14.3 MB (beats 30.57%)  
**Submitted:** 2026-11-28T16:17:52.893Z  

```py
class Solution(object):
    def nextGreaterElements(self, nums):
        n = len(nums)
        ans = [-1] * n
        stack = []
        for i in range(2 * n):
            pos = i % n
            while stack and nums[pos] > nums[stack[-1]]:
                old = stack.pop()
                ans[old] = nums[pos]
            if i < n:
                stack.append(pos)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/next-greater-element-ii/)