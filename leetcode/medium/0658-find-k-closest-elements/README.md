# Find K Closest Elements

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a  **sorted**  integer array `arr`, two integers `k` and `x`, return the `k` closest integers to `x` in the array. The result should also be sorted in ascending order.

An integer `a` is closer to `x` than an integer `b` if:

- |a - x| < |b - x|, or
- |a - x| == |b - x| and a < b

 

Original
Python
 **Example 1:** 

 **Input:**  arr = [1,2,3,4,5], k = 4, x = 3

 **Output:**  [1,2,3,4]

 **Example 2:** 

 **Input:**  arr = [1,1,2,3,4,5], k = 4, x = -1

 **Output:**  [1,1,2,3]

 

 **Constraints:** 

- 1 <= k <= arr.length
- 1 <= arr.length <= 104
- arr is sorted in ascending order.
- -104 <= arr[i], x <= 104

## Solution

**Language:** Python  
**Runtime:** 29 ms (beats 31.75%)  
**Memory:** 13.6 MB (beats 35.50%)  
**Submitted:** 2026-12-11T05:49:23.614Z  

```py
class Solution(object):
    def findClosestElements(self, arr, k, x):
        return sorted(sorted(arr, key=lambda a: abs(a - x))[:k])
```

---

[View on LeetCode](https://leetcode.com/problems/find-k-closest-elements/)