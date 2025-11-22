import time
class Node: #contains data and next memory address
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next #pointer of the next element

class LinkedList:
    def __init__(self):
        self.head =None #creating head in constructor

    def insert_at_beginning(self,data):
        node = Node(data,self.head) # head = 1st node
        self.head = node

    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return

        itr = self.head #else here denotes node
        llstr =''  # while storing we need to create a  variable initialize to 0 or a str

        while itr:
            llstr += str(itr.data) + '-->'
            itr = itr.next
        print(llstr) # print for each loop and stops when none comes

    def insert_at_end(self,data):
        if self.head is None: #if linkedlist is blank
            self.head =Node(data,None) # adds 1st element when list is empty
            return

        itr = self.head # it iterates from last element where the head is
        while itr.next:
            itr = itr.next #if itr.next is not none which means it has some element and while loop stops,same 20
        itr.next =Node(data,None) # if it is none

    def insert_values(self,data_list):
    #empty list
        for data in data_list:
            self.insert_at_end(data)

    def get_length(self):
        count=0
        itr =self.head
        while itr:
            count+=1
            itr =itr.next
        return count

    def remove_at(self,index):
        if index<0 or index>=self.get_length():
            raise Exception("Invalid Index")

        if index == 0:
            self.head =self.head.next
            return

        count=0
        itr= self.head
        while itr:
            if count == index-1:
                itr.next = itr.next.next
                break
            itr =itr.next
            count+=1

    def insert_at(self,index,data):
         if index<0 or index >=self.get_length():
             raise Exception("Invalid index")

         if index ==0:
             self.insert_at_beginning(data) # y not self  before data
             return

         count=0
         itr= self.head
         while itr:
             if count == index-1:
                 node=Node(data,itr.next)
                 itr.next =node
                 break

             itr = itr.next
             count+=1

ll = LinkedList()
ll.insert_at_end(1)
ll.insert_at_end(9)
ll.insert_at_end(67)
ll.insert_at_end(34)
ll.print()






