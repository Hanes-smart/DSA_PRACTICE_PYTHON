from collections import deque

class Trees:
    def __init__(self,val=0,left=None,right=None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)


A = Trees(1)
B = Trees(2)
C = Trees(3)
D = Trees(4)
E = Trees(5)
F = Trees(10)

A.left = B
A.right = C
B.left = D
B.right = E
C.left = F


def pre_order(node): #recursive
    if not node:
        return

    print(node.val)
    pre_order(node.left)
    pre_order(node.right)
pre_order(A)
print("********\n")

def in_order(node):
    if not node:
        return

    in_order(node.left)
    print(node.val)
    in_order(node.right)
in_order(A)
print("********\n")

def pre_order_iterative(node):
    stk = [node]
    while stk:
        node = stk.pop()
        print(node)
        if node.right:
            stk.append(node.right)
        if node.left:
            stk.append(node.left)
pre_order_iterative(A)
print("********\n")



def level_order(node):
    stk = deque()
    stk.append(node)
    while stk:
        node = stk.popleft()
        print(node)
        if node.left:
            stk.append(node.left)
        if node.right:
            stk.append(node.right)
level_order(A)
print("********\n")




