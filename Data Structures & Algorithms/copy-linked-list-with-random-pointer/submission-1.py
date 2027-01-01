"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodeMap={None:None}

        cur=head
        while cur:
            nodeMap[cur]=Node(cur.val)
            cur=cur.next
        
        cur=head
        while cur:
            node2= nodeMap[cur]
            node2.next= nodeMap[cur.next]
            node2.random= nodeMap[cur.random]
            cur=cur.next
        
        return nodeMap[head]
        