"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copy = {}

        old = head
        while old:
            copy[old] = Node(old.val)
            old = old.next

        temp = head
        while temp:
            new_node = copy.get(temp)
            new_node.next = copy.get(temp.next)
            new_node.random = copy.get(temp.random)

            new_node = new_node.next
            temp = temp.next

        return copy.get(head)