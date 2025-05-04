class Hashtable:
    def __init__(self):
        self.Max = 10
        self.arr = [[] for i in range(self.Max)]

    def get_hash(self,key): #hash function
        h =0
        for char in key:
            h += ord(char)
        return h% self.Max

    def __getitem__(self,index):
        h= self.get_hash(index)
        return self.arr[h]

    def __setitem__(self, key, value): # value from
        h = self.get_hash(key)
        found = False
        for idx, element in enumerate(self.arr[h]):
            if len(element) == 2 and element[0]==key:
                self.arr[h][idx] = (key,value)
                found =True
                break

        if not found:
            self.arr[h].append((key,value)) # linked list if key does not exist
    def print(self):
        for x,y in enumerate(self.arr):
            print ([x,y])


hh = Hashtable()
hh.__setitem__('march 6',120)
hh.__setitem__('march 6',78)
hh.__setitem__('march 8',67)
hh.__setitem__('march 9',4)
hh.__setitem__('march 17',459)
hh.__getitem__('march 17')
hh.print()