# Ransom Note

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two strings `ransomNote` and `magazine`, return `true` *if* `ransomNote` *can be constructed by using the letters from* `magazine` *and* `false` *otherwise*.

Each letter in `magazine` can only be used once in `ransomNote`.

 

Original
Python
 **Example 1:** 

```
Input:ransomNote = "a"magazine = "b"Output: false

```

 **Example 2:** 

```
Input:ransomNote = "aa"magazine = "ab"Output: false

```

 **Example 3:** 

```
Input:ransomNote = "aa"magazine = "aab"Output: true

```

 

 **Constraints:** 

- 1 <= ransomNote.length, magazine.length <= 105
- ransomNote and magazine consist of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 77 ms (beats 17.80%)  
**Memory:** 12.3 MB (beats 90.81%)  
**Submitted:** 2026-11-29T05:34:43.656Z  

```py
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        from collections import Counter
        a = Counter(ransomNote)
        b = Counter(magazine)
        for ch in a:
            if a[ch] > b[ch]:      
                return False
        return True
```

---

[View on LeetCode](https://leetcode.com/problems/ransom-note/)