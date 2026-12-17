# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

'''
Remove Nth Node form the end of a list is also know as removing the -> end - n node 
so we need to find the length of the link list subtract n from it and remove that index
'''
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        node = head
        length = 0

        while node:
            length += 1
            node = node.next
        
        if length == 1 and n == 1:
            return None

        index_to_remove = length - n

        print(length)

        print(index_to_remove)

        prev = head
        if index_to_remove != 0:
            for i in range(0, index_to_remove - 1):
                prev = prev.next
            print(prev.val)
            prev.next = prev.next.next
        else:
            return head.next

        return head


        