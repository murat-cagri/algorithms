class Node:
    def __init__(self, key = None, value = None):
        self.key = key
        self.value = value
        self.next = None

class SingleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, key, value):
        new_node = Node(key, value)
        try:
            if self.tail:
                self.tail.next = new_node
                self.tail = new_node
            else:
                self.tail = new_node
                self.head = new_node
            return True
        except Exception as e:
            print(e)
            return False

    def traverse(self):
        current_node = self.head
        while current_node:
            print("/", current_node.key, " - ", current_node.value, "/")
            current_node = current_node.next

    def search(self, key):
        current_node = self.head
        while current_node:
            if current_node.key == key:
                return current_node
            current_node = current_node.next
        return None

class HashTableChaining:
    def __init__(self):
        self.size = 6
        self.count = 0
        self.slots = [None for i in range(self.size)]
        for x in range(self.size):
            self.slots[x] = SingleLinkedList()

    def _hash(self, key):
        hv = 0
        hi = 1
        for ch in key:
            hv = hv + hi * ord(ch)
            hi = hi + 1
        return hv % self.size

    def put(self, key, value):
        h = self._hash(key)
        self.slots[h].append(key, value)

    def get(self, key):
        h = self._hash(key)
        return self.slots[h].search(key) if self.slots[h] is not None else None

    def printHashTable(self):
        print("Hash table is :- \n")
        print("Index \t\tValues\n")
        for x in range(self.size):
            print(x, end="\t\n")
            self.slots[x].traverse()

ht = HashTableChaining()
ht.put("good", "eggs")
ht.put("better", "ham")
ht.put("best", "spam")
ht.put("ad", "do not")
ht.put("ga", "collide")
ht.put("awd", "do not")
ht.printHashTable()