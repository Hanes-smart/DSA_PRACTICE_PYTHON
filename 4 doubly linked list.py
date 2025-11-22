class Node:
    def __init__(self,prev=None,data=None, next=None):

        self.prev = prev
        self.data = data
        self.next = next

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def print_forward(self):
        if self.head is None:
            print("Empty list")
            return

        itr = self.head
        llstr1 = ''
        while itr:
            llstr1 +=  str(itr.data) + '-->'
            itr = itr.next
        print(llstr1)

    # This method prints list in forward direction. Use node.next
    def get_last_node(self):
        itr = self.head
        while itr.next:
            itr = itr.next
        itr = itr.next

    def print_backward(self):
        itr = self.get_last_node()
        llstr1 =''
        while itr:
            llstr1 += str(itr.data) + '-->'
            itr = itr.prev
        print(llstr1)

    def insert_at_beginning(self,data):
        if self.head is None:
            node= Node(None,data,self.head)
            self.head = node
            return

        node =Node(None,data,self.head)
        self.head =node

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(None, data, None)
            return

        itr = self.head
        while itr.next: #this moves to the last node as if itr.next =none loop fails
            itr = itr.next
        itr.next = Node(itr,data,None) # last itr.next

    def insert_at(self, index, data):
        count = 0
        if self.head is None:
            self.head = Node(None,data,None)
            return

        if index ==0:
            self.insert_at_beginning(data)
            return

        itr = self.head
        while itr:
            if count == index-1:
                itr.next = Node(itr.head,data,itr.next.next)
        count+=1
        itr =itr.next

    def print(self):
        if self.head is None:
            print("Empty list")
            return
        itr =self.head
        while itr:
            pass

ll = DoublyLinkedList()
ll.insert_at_end(32)
ll.insert_at_end(34)
ll.insert_at_beginning(3535)
ll.insert_at_beginning(654)
ll.print_backward()
ll.insert_at(1, 78)
ll.print_backward()