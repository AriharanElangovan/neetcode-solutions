# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        newList = ListNode();
        newListCopy = newList;
        while(list1 and list2):
            newNode = None;
            if(list1.val < list2.val):
                newNode = list1;
                list1 = list1.next;
            else:
                newNode = list2;
                list2 = list2.next;
            newListCopy.next = newNode;
            newListCopy = newListCopy.next;
        
        while(list1):
            newNode = list1;
            newListCopy.next = newNode;
            newListCopy = newListCopy.next;
            list1 = list1.next;
        
        while(list2):
            newNode = list2;
            newListCopy.next = newNode;
            newListCopy = newListCopy.next;
            list2 = list2.next;
        return newList.next;
        