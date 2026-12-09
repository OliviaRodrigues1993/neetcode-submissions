# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr =head
        prev = None
        while curr!=None:
            #save the next node:
            nxt = curr.next
            # flip the arrow backwards.
            curr.next = prev
            #move prev forward
            prev =curr
            #move curr forward
            curr = nxt
        return prev



        