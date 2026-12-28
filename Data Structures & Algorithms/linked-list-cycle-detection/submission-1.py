# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        counter = {};
        while(head):
            if(head in counter):
                return True;
            counter[head] = True;
            head = head.next;
        return False;