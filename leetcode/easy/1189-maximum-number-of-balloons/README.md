# Maximum Number of Balloons

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `text`, you want to use the characters of `text` to form as many instances of the word  **"balloon"**  as possible.

You can use each character in `text`  **at most once**. Return the maximum number of instances that can be formed.

 

Original
Python
 **Example 1:** 

```
Input: text = "nlaebolko"
Output: 1

```

 **Example 2:** 

```
Input: text = "loonbalxballpoon"
Output: 2

```

 **Example 3:** 

```
Input: text = "leetcode"
Output: 0

```

 

 **Constraints:** 

- 1 <= text.length <= 104
- text consists of lower case English letters only.

 

 **Note:**  This question is the same as 2287: Rearrange Characters to Make Target String.

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 32.14%)  
**Memory:** 12.1 MB (beats 87.03%)  
**Submitted:** 2026-12-01T12:14:15.553Z  

```py
class Solution(object):
    def maxNumberOfBalloons(self, text):
        from collections import Counter
        word  = "balloon"
        freq_1 = Counter(word)
        freq_2 = Counter(text)
        ans = len(text)
        for i in freq_1:
            possible = freq_2[i] // freq_1[i]
            ans = min(ans, possible)           
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-number-of-balloons/)