# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #split the linken list into 2 

        if not head or not head.next or not head.next.next:
            return
        
        mid = end = head

       # print(mid)
        #print(end)
        #print(head)

        while end.next and end.next.next:
           # print(end.next)
           # print(end.next.next)
           end = end.next.next
           #print("end.val",end.val)
           mid = mid.next
           #print("mid.val",mid.val)

        p2 =mid.next
        mid.next = None

        #print("p2=",p2.val)

        #reverse the p2 linekin list
        prev = None
        while p2 and p2.next:
            p2_next = p2.next
            p2.next=prev
            prev = p2
            p2 = p2_next

        p2.next = prev

        #print("p2 val",p2.val)
        p1 =head
        while p2:
            p1next = p1.next
            p2next = p2.next
            p1.next = p2
            p2.next = p1next

            p1 = p1next
            p2 = p2next
    

        