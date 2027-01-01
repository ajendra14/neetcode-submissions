# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        #check
        # if not head or not head.next or not head.next.next:
        #     return head

        #find middle
        slow, fast = head, head.next 
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        
        second = slow.next
        prev = slow.next= None
        #reverse 2nd half
        cur= second
        while cur:
            temp = cur.next
            cur.next=prev
            prev=cur
            cur=temp

        #merge 
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next= tmp1
            first, second = tmp1, tmp2






