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
        else:
            self.head = new_node
        self.size = self.size + 1

    def pop(self):
        if self.head:
            current_node = self.head
            self.head = current_node.next
            value = current_node.data
            del current_node
            self.size = self.size - 1
            return value
        else:
            return False

    def peek(self):
        return self.head.data if self.head is not None else None


ss = Stack()
ss.push("murat")
ss.push("cagri")

while True:
    value = ss.pop()
    if not value:
        break
    else:
        print(value)

ss.push("murat")
ss.push("cagri")

while True:
    value = ss.pop()
    if not value:
        break
    else:
        print(value)