# Special Positions in a Binary Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an `m x n` binary matrix `mat`, return  *the number of special positions in* `mat` *.* 

A position `(i, j)` is called  **special**  if `mat[i][j] == 1` and all other elements in row `i` and column `j` are `0` (rows and columns are  **0-indexed**).

 

Original
Python
 **Example 1:** 

```
Input: mat = [[1,0,0],[0,0,1],[1,0,0]]
Output: 1
Explanation: (1, 2) is a special position because mat[1][2] == 1 and all other elements in row 1 and column 2 are 0.

```

 **Example 2:** 

```
Input: mat = [[1,0,0],[0,1,0],[0,0,1]]
Output: 3
Explanation: (0, 0), (1, 1) and (2, 2) are special positions.

```

 

 **Constraints:** 

- m == mat.length
- n == mat[i].length
- 1 <= m, n <= 100
- mat[i][j] is either 0 or 1.

## Solution

**Language:** Python  
**Runtime:** 15 ms (beats 33.75%)  
**Memory:** 12.4 MB (beats 35.00%)  
**Submitted:** 2026-12-16T10:58:04.865Z  

```py
class Solution(object):
    def numSpecial(self, mat):
        rows = len(mat)        
        cols = len(mat[0])   
        row_sum = [0]* rows
        cols_sum = [0]* cols
        for i in range(rows):
            for j in range(cols):
                row_sum[i] += mat[i][j]
                cols_sum[j] += mat[i][j]
        ans = 0
        for i in range(rows):
            for j in range(cols):
                if mat[i][j] == 1 and row_sum[i] == 1 and cols_sum[j] == 1:
                    ans += 1
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/special-positions-in-a-binary-matrix/)