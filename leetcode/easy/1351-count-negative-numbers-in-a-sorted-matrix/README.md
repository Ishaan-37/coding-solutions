# Count Negative Numbers in a Sorted Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a `m x n` matrix `grid` which is sorted in non-increasing order both row-wise and column-wise, return *the number of **negative** numbers in* `grid`.

 

Original
Python
 **Example 1:** 

```
Input: grid = [[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]
Output: 8
Explanation: There are 8 negatives number in the matrix.

```

 **Example 2:** 

```
Input: grid = [[3,2],[1,0]]
Output: 0

```

 

 **Constraints:** 

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 100`
- `-100 <= grid[i][j] <= 100`

 

 **Follow up:** Could you find an `O(n + m)` solution?

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 38.52%)  
**Memory:** 13 MB (beats 74.06%)  
**Submitted:** 2026-12-27T11:22:42.784Z  

```py
class Solution(object):
    def countNegatives(self, grid):
        ans = []
        for row in grid:
            for num in row:
                if num < 0:
                    ans.append(num)
        return len(ans)
```

---

[View on LeetCode](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)