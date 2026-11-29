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
**Runtime:** 65 ms (beats 23.22%)  
**Memory:** 12.4 MB (beats 60.08%)  
**Submitted:** 2026-11-29T05:35:59.138Z  

```py
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        from collections import Counter
        return not (Counter(ransomNote) - Counter(magazine))
```

---

[View on LeetCode](https://leetcode.com/problems/ransom-note/)