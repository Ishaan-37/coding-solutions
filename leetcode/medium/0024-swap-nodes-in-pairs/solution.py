class Solution(object):
    def swapPairs(self, head):
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next
        i = 0
        while i + 1 < len(nodes):
            nodes[i], nodes[i+1] = nodes[i+1], nodes[i]
            i += 2
        for i in range(len(nodes)-1):
            nodes[i].next = nodes[i+1]
        if nodes:
            nodes[-1].next = None
            return nodes[0]
        return None