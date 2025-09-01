class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.tail.next = self.tail
            self.tail.prev = self.tail
        else:
            self.tail.next = new_node
            current_tail = self.tail
            self.tail = new_node
            self.tail.prev = current_tail
            self.tail.next = self.head
            self.head.prev = self.tail
        self.size = self.size + 1

    def remove(self, data):
        current_node = previous_node = self.head
        
        found = False
        counter = 0
        while current_node and counter < self.size:
            if current_node.data == data:
                found = True
                break
            previous_node = current_node
            current_node = current_node.next
            counter = counter + 1

        if not found:
            return "No such element"

        if current_node == self.head:
            current_node.next.prev = self.tail
            self.head = current_node.next
            self.tail.next = self.head
            del current_node
        elif current_node == self.tail:
            current_node.prev.next = self.head
            self.head = current_node.prev
            self.tail = current_node.prev
            del current_node
        else:
            previous_node.next = current_node.next
            current_node.next.prev = previous_node
            del current_node
        self.size = self.size - 1


    def get(self, index):
        current_node = self.head
        for idx in range(index):
            current_node = current_node.next
        return current_node.data

    def print_items(self):
        for idx in range(self.size):
            print(self.get(idx))


ll = DLL()
ll.append("murat")
ll.append("cagri")
ll.append("1")
ll.print_items()
print("========================")
ll.remove("murat")
ll.print_items()
print("========================")
ll.remove("1")
ll.print_items()
print("========================")
ll.append("murat")
ll.append("cagri")
ll.append("1")
ll.print_items()
print("========================")
ll.remove("murat")
ll.print_items()
print("========================")
ll.remove("cagri")
ll.print_items()
print("========================")
ll.remove("cagri")
ll.print_items()
print("========================")
ll.remove("1")
ll.remove("asa")
ll.print_items()
print("========================")
ll.append("murat")
ll.append("cagri")
ll.append("1")
ll.print_items()
print("========================")
