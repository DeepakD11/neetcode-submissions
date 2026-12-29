# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        nextloc = head
        itr = head
        while itr:
            nextloc = itr.next
            itr.next = prev
            prev = itr
            itr = nextloc
        return prev
        