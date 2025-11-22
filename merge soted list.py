# Definition for singly-linked list.
class ListNode:
    def __init__(self, val, next ):
        self.val = val
        self.next = next

class Solution:
    def __init__(self):
        self.head = None

    def push(self, val):
        if self.head is None:
            self.head = ListNode(val, None)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = ListNode(val, None)

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.push(data)

    def print(self):

        itr = self.head
        llstr = []
        while itr:
            llstr.append(itr.val)
            itr = itr.next
        return llstr

    def mergeTwoLists(self, list1, list2):
        p_curr = list1.head
        q_curr = list2.head

        while p_curr is not None and q_curr is not None:
            p_next = p_curr.next
            q_next = q_curr.next

            p_curr.next = q_curr
            q_curr.next = p_next

            p_curr = p_next
            q_curr = q_next
            list2.head = q_curr


List1 = Solution()
List2 = Solution()
List1.insert_values([1,2,4])
List2.insert_values([1,3,4])
List1.mergeTwoLists(List1, List2)
print(List1.print())
print(List2.print())







