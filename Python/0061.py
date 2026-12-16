# Rotate List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head
        temp = head
        count = 1

        while temp.next:
            count += 1
            temp = temp.next

        if k == 0:
            return head

        temp.next = head
        temp = head

        k = k % count
        pos = count - k

        
        for i in range(pos - 1):
            temp = temp.next
        
        head = temp.next
        temp.next = None

        return head
