# Number of Segments in a String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s`, return  *the number of segments in the string*.

A  **segment**  is defined to be a contiguous sequence of  **non-space characters**.

 

Original
Python
 **Example 1:** 

```
Input: s = "Hello, my name is John"
Output: 5
Explanation: The five segments are ["Hello,", "my", "name", "is", "John"]

```

 **Example 2:** 

```
Input: s = "Hello"
Output: 1

```

 

 **Constraints:** 

- 0 <= s.length <= 300
- s consists of lowercase and uppercase English letters, digits, or one of the following characters "!@#$%^&*()_+-=',.:".
- The only space character in s is ' '.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.1 MB (beats 84.34%)  
**Submitted:** 2026-12-01T12:25:04.844Z  

```py
class Solution(object):
    def countSegments(self, s):
        ans = s.split()
        return len(ans)
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-segments-in-a-string/)