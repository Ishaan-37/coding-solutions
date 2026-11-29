# Reverse String II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` and an integer `k`, reverse the first `k` characters for every `2k` characters counting from the start of the string.

If there are fewer than `k` characters left, reverse all of them. If there are less than `2k` but greater than or equal to `k` characters, then reverse the first `k` characters and leave the other as original.

 

Original
Python
 **Example 1:** 

```
Input: s = "abcdefg", k = 2
Output: "bacdfeg"

```

 **Example 2:** 

```
Input: s = "abcd", k = 2
Output: "bacd"

```

 

 **Constraints:** 

- 1 <= s.length <= 104
- s consists of only lowercase English letters.
- 1 <= k <= 104

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.2 MB (beats 97.42%)  
**Submitted:** 2026-11-29T09:57:47.933Z  

```py
class Solution(object):
    def reverseStr(self, s, k):
        rev = ""
        for i in range(0, len(s), 2*k):
            a = s[i:i+k]
            b = s[i+k:i+2*k]
            rev += a[::-1] + b
        return rev
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-string-ii/)