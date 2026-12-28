# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if(head):
            slow = head.next if head.next else ListNode();
            fast = head.next.next if head.next else ListNode();
            while(slow and fast):
                if(slow == fast):
                    return True;
                slow = slow.next;
                fast = fast.next.next if fast.next else ListNode();
        return False;