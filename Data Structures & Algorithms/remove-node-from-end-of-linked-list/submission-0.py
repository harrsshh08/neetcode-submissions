# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        count = 0

        while temp:
            count += 1
            temp = temp.next

        i = 0
        temp = head
        while i < count - n - 1:
            temp = temp.next
            i += 1
        if count == n:
            head = head.next
        else:
            temp.next = temp.next.next if temp.next.next else None

        return head