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