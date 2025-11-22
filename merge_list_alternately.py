class Node:
    def __init__(self,data,next):
        self.data =data
        self.next = None
class mergeList:
    def __init__(self):
        self.head = None

    def insert(self,data):
        if self.head is None:
            self.head = Node(data,None)
            return

        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data,None)

    def merge(self,p,q):
        p_curr = p.head #1
        q_curr = q.head #A

        while p_curr!= None and q_curr!= None :
            p_next =p_curr.next # 1 --> 2 --> 3 --> 4
            q_next =q_curr.next # A --> B --> C --> D

            p_curr.next = q_curr # 1 --> A --> / 2 --> B -->/ 3 -->C
            q_curr.next = p_next # A --> 2 --> / B --> 3 -->/ C -->4
            #p : 1-->A-->2-->3-->4

            p_curr = p_next  # p_curr is 2 / 3 /4 / null
            q_curr = q_next  # q_curr is B /C /D /E
            q.head = q_curr  # q.head is B /C /D /E

    def print(self):
        if self.head is None:
            print("Empty")

        llstr =''
        itr = self.head
        while itr:
            llstr += str(itr.data) + '-->'
            itr = itr.next
        print(llstr)
llist1 = mergeList()
llist2 =mergeList()

llist1.insert(1)
llist1.insert(2)
llist1.insert(3)
llist1.insert(4)
print("First Linked List")
llist1.print()

llist2.insert("A")
llist2.insert("B")
llist2.insert("C")
llist2.insert("D")
llist2.insert("E")
print("Second Linked List")
llist2.print()

print("Modified List")
llist1.merge(p=llist1,q=llist2)

llist1.print()
llist2.print()


