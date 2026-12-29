# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        second_half = ListNode()

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next
        slow.next = None

        prev = None
        curr = second_half

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        final = temp = ListNode()
        i = 1
        while head and prev:
            if i%2:
                temp.next = head
                head = head.next
                temp = temp.next
            else:
                temp.next = prev
                prev = prev.next
                temp = temp.next
            i += 1
        
        temp.next = head or prev
        head = temp.next

        return
