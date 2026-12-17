# Lucky Numbers in a Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an `m x n` matrix of  **distinct** numbers, return  *all  **lucky numbers**  in the matrix in  **any** order*.

A  **lucky number**  is an element of the matrix such that it is the minimum element in its row and maximum in its column.

 

Original
Python
 **Example 1:** 

```
Input: matrix = [[3,7,8],[9,11,13],[15,16,17]]
Output: [15]
Explanation: 15 is the only lucky number since it is the minimum in its row and the maximum in its column.

```

 **Example 2:** 

```
Input: matrix = [[1,10,4,2],[9,3,8,7],[15,16,17,12]]
Output: [12]
Explanation: 12 is the only lucky number since it is the minimum in its row and the maximum in its column.

```

 **Example 3:** 

```
Input: matrix = [[7,8],[1,2]]
Output: [7]
Explanation: 7 is the only lucky number since it is the minimum in its row and the maximum in its column.

```

 

 **Constraints:** 

- m == mat.length
- n == mat[i].length
- 1 <= n, m <= 50
- 1 <= matrix[i][j] <= 105.
- All elements in the matrix are distinct.

## Solution

**Language:** Python  
**Runtime:** 221 ms (beats 5.10%)  
**Memory:** 12.3 MB (beats 59.22%)  
**Submitted:** 2026-12-17T13:50:45.173Z  

```py
class Solution(object):
    def luckyNumbers(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        ans = []
        for i in range(rows):
            for j in range(cols):
                row_min = min(matrix[i])
                col_max = max(matrix[r][j] for r in range(rows))
                if matrix[i][j] == row_min and matrix[i][j] == col_max:
                    ans.append(matrix[i][j])  
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/lucky-numbers-in-a-matrix/)