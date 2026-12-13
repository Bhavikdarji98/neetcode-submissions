# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            # save next node
            next_node = curr.next
            # change curr node pointer
            curr.next = prev
            # move prev pointer
            prev = curr
            # set curr
            curr = next_node
        
        return prev