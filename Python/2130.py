# Maximum Twin Sum of a Linked List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        cur = slow

        while cur:
            nextNode = cur.next
            cur.next = prev
            prev = cur
            cur = nextNode

        first = head
        second = prev

        max_sum = 0

        while second:
            max_sum = max(max_sum, first.val + second.val)
            second = second.next
            first = first.next
        return max_sum
