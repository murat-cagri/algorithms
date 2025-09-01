class Node:
    def __init__(self, data = None):
        self.data = data
        self.next = None
        self.prev = None

class CDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)
        if self.head == None:
           self.head = new_node
           self.tail = new_node
           self.tail.next = self.tail
           self.tail.prev = self.tail
        else:
            self.tail.next = new_node
            new_node.next = self.head
            new_node.prev = self.tail
            self.tail = new_node
            self.head.prev = new_node

        self.size = self.size + 1
        return True

    def print(self):
        current_node = self.head
        print("[ ", end="")
        for i in range(self.size):
            print(current_node.data, end=" ")
            current_node = current_node.next
        print("]")

    def delete(self, data):
        current_node = previous_node = self.head
        found = False
        for node_idx in range(self.size):
            if current_node.data == data:
                found = True
                if current_node == self.head and current_node == self.tail:
                    self.head = None
                    self.tail = None
                elif current_node == self.head:
                    self.tail.next = current_node.next
                    current_node.next.prev = self.tail
                elif current_node == self.tail:
                    self.head.prev = self.tail.prev
                    self.tail.prev.next = self.head
                    self.tail = current_node.next
                else:
                    previous_node.next = current_node.next
                    current_node.next.prev = previous_node
                break

            else:
                previous_node = current_node
                current_node = current_node.next

        self.size = self.size - 1 if found else self.size
        return found

cdll = CDLL()
cdll.append(1)
cdll.append(3)
cdll.append(0)
cdll.append(213)
cdll.append(22)
cdll.print()
cdll.delete(3)
cdll.print()
cdll.delete(213)
cdll.print()
cdll.delete(22)
cdll.print()
cdll.delete(0)
cdll.print()
cdll.delete(1)
cdll.print()
cdll.append(1)
cdll.append(3)
cdll.append(0)
cdll.append(213)
cdll.append(22)
cdll.print()
cdll.delete(23)
cdll.print()
