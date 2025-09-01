from collections import deque

class MinHeap:
    def __init__(self):
        self.size = 0
        self.heap = [0]

    def insert(self, data):
        self.heap.append(data)
        self.size = self.size + 1
        k = self.size
        while k // 2 > 0:
            if self.heap[k // 2] > self.heap[k]:
                self.heap[k // 2], self.heap[k] = self.heap[k], self.heap[k // 2]
                k = k // 2
            else:
                break
        return True

    def print(self):
        if self.size:
            k = 0
            level = 0
            while k < self.size:
                level_of_nodes = []
                for i in range(1, 2 ** level + 1):
                    if k + i <= self.size:
                        level_of_nodes.append(self.heap[k + i])
                print(level_of_nodes)
                k = k + 2 ** level
                level = level + 1
        else:
            print("No elements found")


h = MinHeap()
for i in (4, 8, 7, 2, 9, 10, 5, 1, 3, 6, 11):
    h.insert(i)
h.print()