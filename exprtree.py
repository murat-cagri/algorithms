class TreeNode:
    def __init__(self, data = None):
        self.data = data
        self.left_subtree = None
        self.right_subtree = None

class Stack:
    def __init__(self):
        self.sl = []

    def append(self, data):
        self.sl.append(data)

    def pop(self):
        return self.sl.pop()

s = Stack()
expr = "4 5 + 5 3 - *".split()

def calc(node):
    if node.data == "+":
        return calc(node.left_subtree) + calc(node.right_subtree)
    elif node.data == "-":
        return calc(node.left_subtree) - calc(node.right_subtree)
    elif node.data == "*":
        return calc(node.left_subtree) * calc(node.right_subtree)
    elif node.data == "/":
        return calc(node.left_subtree) / calc(node.right_subtree)
    else:
        return node.data

for ch in expr:
    if ch in "+-*/":
        node = TreeNode(ch)
        node.right_subtree = s.pop()
        node.left_subtree = s.pop()
    else:
        node = TreeNode(int(ch))
    s.append(node)

root = s.pop()
value = calc(root)
print(value)