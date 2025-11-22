class Node:
    def __init__(self,data,next):
        self.data=data
        self.next=next

class LinkedList: # replace linkedlist by node
    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data): # only for passing arguement no need to check the list is empty are not as the head gonna travels
        node = Node(data,self.head)
        self.head = node

    def insert_at_end(self,data):#check if list is empty for inserting at end
        if self.head is None:
            self.head = Node(data,None)
            return

        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next=Node(data,None)

    def remove_at(self,index):
        count =0
        if index ==0:
            self.head =self.head.next

        itr =self.head
        while itr:
            if count == index-1:
                itr.next = itr.next.next
            itr =itr.next
            count+=1

    def length(self):
        itr =self.head
        count =0
        while itr :
            itr=itr.next
            count += 1

        return count

    def insert_values(self,data_list):
        for data in data_list:
            self.insert_at_end(data)

    def insert_after_value(self, data_after, data_to_insert):
        if self.head is None:
            return

        if self.head.data == data_after:
            self.head.next = Node(data_to_insert, self.head.next)
            return

        itr = self.head
        while itr:
            if itr.data == data_after:
                itr.next = Node(data_to_insert, itr.next)
                break
            itr = itr.next
    # Search for first occurance of data_after value in linked list
    # Now insert data_to_insert after data_after node
    def remove_by_value(self, data):

        if self.head.data == data:
            self.head = self.head.next
            return

        itr =self.head
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                break
            itr =itr.next
        return


    # Remove first node that contains data

    def print(self):
        if self.head is None:
            print("Empty list")
            return

        itr = self.head
        llstr=''
        while itr:
            llstr += str(itr.data) + '-->'
            itr =itr.next
        print(llstr)

if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_values(["banana", "mango", "grapes", "orange"])
    ll.insert_after_value("mango", "apple")  # insert apple after mango
    ll.print()
    ll.remove_by_value("orange")  # remove orange from linked list
    ll.print()
    ll.remove_by_value("banana")
    ll.remove_by_value("mango")
    ll.remove_by_value("apple")
    ll.remove_by_value("grapes")
    ll.print()



def lengthOfLastWord():
    out ,i= 0
    word = reversed("helo")
    print(len(word))





