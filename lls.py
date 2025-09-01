class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, data):
        new_node = Node(data)
        if self.top:
            new_node.next = self.top
            self.top = new_node
        else:
            self.top = new_node
        self.size = self.size + 1

    def pop(self):
        if self.top:
            data = self.top.data
            self.top = self.top.next
            self.size = self.size - 1
            return data
        else:
            print("No element exists to pop")
            return None

    def iter(self):
        current = self.top
        print("[", end=" ")
        while current:
            print(current.data, end=" ")
            current = current.next
        print("]")

ss = Stack()
ss.push("murat")
ss.push("cagri")
ss.iter()
ss.pop()
ss.iter()
