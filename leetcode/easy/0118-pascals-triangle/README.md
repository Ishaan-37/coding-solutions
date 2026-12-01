# Pascal's Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer `numRows`.

Return the first `numRows` of  **Pascal's triangle**.

In  **Pascal's triangle**, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:

 

Original
Python
 **Example 1:** 

```
Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

```

 **Example 2:** 

```
Input: numRows = 1
Output: [[1]]

```

 

 **Constraints:** 

- 1 <= numRows <= 30

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.1 MB (beats 65.75%)  
**Submitted:** 2026-12-01T11:35:14.535Z  

```py
class Solution(object):
    def generate(self, numRows):
        ans = []
        for i in range(numRows):            
            val = 1
            row = [1]
            for j in range(i):
                val = val *(i-j) // (j+1)
                row.append(val)
            ans.append(row)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/pascals-triangle/)