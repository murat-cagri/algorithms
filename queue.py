class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None
        self.previous = None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.tail:
            self.tail.next = new_node
            new_node.previous = self.tail
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node
        self.size = self.size + 1

    def dequeue(self):
        if self.head:
            value = self.head.data
            dequeue_node = self.head
            self.head = self.head.next
            if self.size > 1:
                self.head.previous = None
            else:
                self.tail = self.head
            del dequeue_node
            self.size = self.size - 1
            return value
        else:
            return False

ss = Queue()
ss.enqueue("murat")
ss.enqueue("cagri")
ss.enqueue("kara")

while True:
    val = ss.dequeue()
    if val == False:
        break
    else:
        print(val)
