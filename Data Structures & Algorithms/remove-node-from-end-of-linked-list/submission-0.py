# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy= ListNode(0, head)
        cur1=head
        while n>0:
            cur1=cur1.next
            n-=1
        
        cur2=dummy
        while cur1:
            cur1=cur1.next
            cur2=cur2.next
        
        cur2.next=cur2.next.next

        return dummy.next
        