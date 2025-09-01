class Node:
    def __init__(self, data = None):
        self.data = data
        self.left_subtree = None
        self.right_subtree = None
class BST:
    def __init__(self):
        self.root = None

    def append(self, data):
        new_node = Node(data)
        if self.root is None:
            self.root = new_node

        else:
            current_node = self.root
            while True:
                if current_node.data > data:
                    if current_node.left_subtree is None:
                        current_node.left_subtree = new_node
                        break
                    else:
                        current_node = current_node.left_subtree
                elif current_node.data < data:
                    if current_node.right_subtree is None:
                        current_node.right_subtree = new_node
                        break
                    else:
                        current_node = current_node.right_subtree
        return True

    def get_node_w_parent(self, data):
        if data == self.root.data:
            return self.root, None
        else:
            current_node = parent_node = self.root
            found = False
            while current_node:
                if current_node.data == data:
                    found = True
                    break
                else:
                    parent_node = current_node
                    if current_node.data < data:
                        current_node = current_node.right_subtree
                    elif current_node.data > data:
                        current_node = current_node.left_subtree
            if found == True:
                return current_node, parent_node
            else:
                return None, None

    def delete(self, data):
        current_node, parent_node = self.get_node_w_parent(data)
        if current_node is None and parent_node is None:
            return print("No such element in the data")

        if current_node.left_subtree and current_node.right_subtree:
            current_node_child = 2
        elif current_node.left_subtree or current_node.right_subtree:
            current_node_child = 1
        else:
             current_node_child = 0

        if current_node_child == 2:
            parent_of_leftmost = current_node
            leftmost_child = current_node.right_subtree
            while leftmost_child.left_subtree:
                parent_of_leftmost = leftmost_child
                leftmost_child = leftmost_child.left_subtree
            current_node.data = leftmost_child.data
            if parent_of_leftmost.left_subtree:
                parent_of_leftmost.left_subtree = leftmost_child.right_subtree
            elif parent_of_leftmost.right_subtree == leftmost_child:
                parent_of_leftmost.right_subtree = leftmost_child.right_subtree

        elif current_node_child == 1:
            child = current_node.left_subtree if current_node.left_subtree else current_node.right_subtree
            if parent_node:
                if parent_node.left_subtree == current_node:
                    parent_node.left_subtree = child
                else:
                    parent_node.right_subtree = child
            else:
                self.root = child

        else:
            if parent_node:
                if parent_node.left_subtree == current_node:
                    parent_node.left_subtree = None
                else:
                    parent_node.right_subtree = None
            else:
                self.root = None
    

    def inorder_traversal(self, current_node):
        if current_node is None:
            return
        self.inorder_traversal(current_node.left_subtree)
        print(current_node.data)
        self.inorder_traversal(current_node.right_subtree)

    def postorder_traversal(self):
        pass

    def preorder_traversal(self):
        pass

bst = BST()

bst.append(321)
bst.append(1)
bst.append(333)
bst.append(2)
bst.append(21)
bst.append(22)
bst.append(19)
bst.inorder_traversal(bst.root)
bst.delete(333)
bst.delete(321)
bst.delete(19)
bst.delete(2)
bst.inorder_traversal(bst.root)