class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
        self.head = new_node
        self.size = self.size + 1

    def pop(self):
        if self.head:
            data = self.head.data
            self.head = self.head.next
            self.size = self.size - 1
            return data
        else:
            return None

class Queue:
    def __init__(self):
        self.stack1 = Stack()
        self.stack2 = Stack()

    def enqueue(self, data):
        self.stack1.push(data)

    def dequeue(self):
        while True:
            data = self.stack1.pop()
            if data is None:
                break
            else:
                self.stack2.push(data)
        dequeue_element = self.stack2.pop()
        while True:
            data = self.stack2.pop()
            if data is None:
                break
            else:
                self.stack1.push(data)
        return dequeue_element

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