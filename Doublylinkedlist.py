class DoublyNode:
    def __init__(self,val,next= None,prev=None):
        self.val = val
        self.next = next
        self.prev = prev
        def __str__(self):
            return str(self.val)

head =  DoublyNode(1)
A = DoublyNode(6)
B = DoublyNode(2)
C = DoublyNode(3)
tail = DoublyNode(4)

head.next = A
A.prev = head
A.next = B
B.prev = A
B.next = C
C.prev = B
C.next =tail
tail.prev = C
# head and tail is the variable making reference to the object

def display(head):
    curr =head
    element =[]
    while curr:
        element.append(str(curr.val)) # str because join is a string method can't operate with integers
        curr = curr.next
    print(' <-> '.join(element))
display(head)

def insert_at_beginning(val,head,tail):
    new_node = DoublyNode(val,next= head)
    head.prev = new_node
    return new_node,tail
head,tail = insert_at_beginning(99,head,tail)
display(head)

