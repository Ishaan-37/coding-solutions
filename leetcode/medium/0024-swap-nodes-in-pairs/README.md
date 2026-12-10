# Swap Nodes in Pairs

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)

 

 **Example 1:** 

 **Input:**  head = [1,2,3,4]

 **Output:**  [2,1,4,3]

 **Explanation:** 

 **Example 2:** 

 **Input:**  head = []

 **Output:**  []

 **Example 3:** 

 **Input:**  head = [1]

 **Output:**  [1]

 **Example 4:** 

 **Input:**  head = [1,2,3]

 **Output:**  [2,1,3]

 

 **Constraints:** 

- The number of nodes in the list is in the range [0, 100].
- 0 <= Node.val <= 100

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.3 MB (beats 32.36%)  
**Submitted:** 2026-12-10T15:51:55.274Z  

```py
class Solution(object):
    def swapPairs(self, head):
        if not head or not head.next:
            return head
            
        # 1. Put all nodes into a normal Python list
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next
            
        # 2. Swap every pair in the list (just like an array!)
        for i in range(0, len(nodes) - 1, 2):
            nodes[i], nodes[i + 1] = nodes[i + 1], nodes[i]
            
        # 3. Reconnect the .next arrows in the new order
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        nodes[-1].next = None
        
        return nodes[0]
```

---

[View on LeetCode](https://leetcode.com/problems/swap-nodes-in-pairs/)