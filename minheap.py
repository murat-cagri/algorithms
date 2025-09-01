class MinHeap:
    def __init__(self):
        self.heap = [0]
        self.size = 0

    def insert(self, item):
        try:
            self.heap.append(item)
            self.size = k = self.size + 1
            while k//2 > 0:
                if self.heap[k//2] > self.heap[k]:
                    self.heap[k//2], self.heap[k] = self.heap[k], self.heap[k//2]
                    k = k // 2
                else:
                    break
            return True
        except Exception as E:
            print(E)
            return False

    def minchild(self, k):
        if k*2 + 1 > self.size:
            return k * 2
        elif self.heap[k*2 + 1] > self.heap[k*2]:
            return k * 2
        else:
            return k * 2 + 1

    def sink(self, k):
        while k*2 <= self.size:
            mc = self.minchild(k)
            if self.heap[mc] < self.heap[k]:
                self.heap[k], self.heap[mc] = self.heap[mc], self.heap[k]
            k = mc

    def delete_at_root(self):
        data = self.heap[1]
        self.heap[1] = self.heap[-1]
        self.heap.pop(-1)
        self.size = self.size - 1
        self.sink(1)
        return data

    def heap_sort(self):
        sorted_list = []
        for node in range(self.size):
            data = self.delete_at_root()
            sorted_list.append(data)
        for item in sorted_list:
            self.insert(item)
        return sorted_list

h = MinHeap()
for i in (2, 3, 5, 7, 9, 10, 6):
    h.insert(i)
print(h.heap)
print(h.heap_sort())
n = h.delete_at_root()
print(n)
print(h.heap)
