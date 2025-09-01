class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None

n1 = Node("m1")
print(n1.data)

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def iter(self):
        current_node = self.head
        while current_node:
            val = current_node.data
            current_node = current_node.next
            yield val

    def append(self, data):
        node = Node(data)
        if self.size == 0:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size = self.size + 1

    def delete(self, rdata):
        current_node = self.head
        previous_node = self.head
        not_found = True
        while not_found and current_node:
            if current_node.data == rdata:
                not_found = False
                break
            previous_node = current_node
            current_node = current_node.next

        if not_found == False:
            if current_node == self.tail:
                previous_node.next = None
                self.tail = previous_node
                del current_node
            else:
                previous_node.next = current_node.next
                del current_node
            self.size = self.size - 1
            return True
        else:
            return False

ll = LinkedList()
ll.append("murat")
ll.append("cagri")
ll.append("1")
for word in ll.iter():
    print(word)
ll.delete("cagri")
for word in ll.iter():
    print(word)
ll.delete("1")
for word in ll.iter():
    print(word)
print("===========================")
ll.append("murat")
ll.append("cagri")
ll.append("1")
for word in ll.iter():
    print(word)