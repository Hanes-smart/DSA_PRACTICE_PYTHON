class SinglyNode:
    def __init__(self,val, next= None):
        self.val = val
        self.next = None

head = SinglyNode(1)
A = SinglyNode(3)
B = SinglyNode(4)
C = SinglyNode(7)

head.next = A
A.next =B
B.next =C

curr = head
while curr:
    print(curr.val)
    curr = curr.next

def display():
    curr = head
    element =[]
    while curr:
        element.append(str(curr.val))
        curr = curr.next
    print("->".join(element))
display()

def search(val):
    curr = head
    while curr:
        if curr.val == val:
            return val
        curr = curr.next
    return False
print(search(3))












