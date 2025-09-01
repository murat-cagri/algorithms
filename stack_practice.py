class Stack:
    def __init__(self):
        self.elms = []

    def push(self, data):
        try:
            self.elms.append(data)
        except Exception as E:
            print(E)

    def pop(self):
        try:
            last_element = self.elms[-1] if len(self.elms) > 0 else None
            self.elms.pop(len(self.elms) - 1)
            return last_element
        except Exception as E:
            print(E)

    def print(self):
        print("[ ", end="")
        for item in self.elms:
            print(item, end=" ")
        print("]")

ss = Stack()
ss.push("murat")
ss.push("cagri")
ss.print()
ss.pop()
ss.print()
