# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def __init__(self):
        self.h = None

    def reverseList(self, head):
        for data in head:
            node = ListNode(data, self.h)
            self.h = node
        return self.display()


    def display(self):
        curr = self.h
        element = []
        while curr:
            element.append(str(curr.val))
            curr = curr.next
        print("->".join(element))


S = Solution()
S.reverseList([1, 2, 3, 4, 5])


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def __init__(self):
        self.h = None

    def insert(self, val):
        if self.h is None:  # check
            self.head = LinkNode(val, None)
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = LinkNode(val, None)
        curr = curr.next
        head =
        return insert

    def insert_at_begginng(self, data):
        for d in data:
            node = ListNode(d, self.h)
            self.h = node
        return

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = self.h
        node = ListNode(d, self.h)
        self.h = node

        element = []
        while curr:
            element.append(str(curr.val))
            curr = curr.next
        print(element)


S = Solution()
S.insert_at_begginng([1, 2, 3, 4, 5])
S.reverseList(head)
