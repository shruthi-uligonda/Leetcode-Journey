 # Remove Duplicates from Sorted List II

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        dummy = ListNode(0, head)
        temp = head
        prev = None
        last_prev = dummy
        while temp:
            if temp.next and temp.val == temp.next.val:
                dup_val = temp.val
                while temp and temp.val == dup_val:
                    prev = temp
                    temp = temp.next
                last_prev.next = temp
            else:
                prev = temp
                last_prev = prev
                temp = temp.next
        return dummy.next
