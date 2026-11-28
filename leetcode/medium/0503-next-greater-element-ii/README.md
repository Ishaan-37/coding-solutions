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
**Runtime:** 6667 ms (beats 6.80%)  
**Memory:** 14.2 MB (beats 49.20%)  
**Submitted:** 2026-11-28T12:25:38.835Z  

```py
class Solution(object):
    def nextGreaterElements(self, nums):
        n = len(nums)
        ans = []
        for i in range(n):
            found = -1
            for j in range(i+1, i+n):
                if nums[i] < nums[j % n]:
                    found = nums[j % n]
                    break
            ans.append(found)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/next-greater-element-ii/)