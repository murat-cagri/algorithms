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
        try:
            new_data = Node(data)
            if self.tail:
                new_data.previous = self.tail
                self.tail.next = new_data
                self.tail = new_data

            else:
                self.head = new_data
                self.tail = new_data

            self.size = self.size + 1
        except Exception as E:
            print(E)

    def dequeue(self):
        if self.head:
            data = self.head.data
            if self.head.next:
                self.head.next.previous = None
            self.head = self.head.next
            self.size = self.size - 1

            return data
        else:
            return None

ss = Queue()
ss.enqueue("murat")
ss.enqueue("cagri")
ss.enqueue("kara")

while True:
    val = ss.dequeue()
    if val is None:
        break
    else:
        print(val)
