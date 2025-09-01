from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left_subtree = None
        self.right_subtree = None

class SBT:
    def __init__(self):
        self.root = None

    def append(self, data):
        new_node = Node(data)
        if self.root:
            current_node = self.root
            while True:
                if current_node.data < data:
                    if current_node.right_subtree is None:
                        current_node.right_subtree = new_node
                        break
                    else:
                        current_node = current_node.right_subtree
                elif current_node.data > data:
                    if current_node.left_subtree is None:
                        current_node.left_subtree = new_node
                        break
                    else:
                        current_node = current_node.left_subtree

        else:
            self.root = new_node

    def search_node(self, data):
        current_node = self.root
        while True:
            if current_node.data == data:
                print("Node found with data: ", data)
                return current_node
            elif current_node.data < data:
                if current_node.right_subtree:
                    current_node = current_node.right_subtree
                else:
                    print("No such node found")
                    break
            elif current_node.data > data:
                if current_node.left_subtree:
                    current_node = current_node.left_subtree
                else:
                    print("No such node found")
                    break

    def get_node_w_parent(self, data):
        parent = None
        current = self.root
        while current:
            if data == current.data:
                return current, parent
            elif data < current.data:
                parent, current = current, current.left_subtree
            else:
                parent, current = current, current.right_subtree
        return None, None

    def delete(self, data):
        node_to_delete, parent = self.get_node_w_parent(data)
        if node_to_delete is None:
            return
        if node_to_delete.left_subtree and node_to_delete.right_subtree:
            successor = previous = node_to_delete.right_subtree
            while True:
                if successor.left_subtree:
                    previous = successor
                    successor = successor.left_subtree
                else:
                    node_to_delete.data = successor.data
                    if successor == node_to_delete.right_subtree:
                        node_to_delete.right_subtree = successor.right_subtree
                    else:
                        previous.left_subtree = successor.right_subtree
                    break
        elif node_to_delete.left_subtree:
            if parent:
                if node_to_delete == parent.left_subtree:
                    parent.left_subtree = node_to_delete.left_subtree
                elif node_to_delete == parent.right_subtree:
                    parent.right_subtree = node_to_delete.left_subtree
            else:
                self.root = node_to_delete.left_subtree
        elif node_to_delete.right_subtree:
            if parent:
                if node_to_delete == parent.left_subtree:
                    parent.left_subtree = node_to_delete.right_subtree
                elif node_to_delete == parent.right_subtree:
                    parent.right_subtree = node_to_delete.right_subtree
            else:
                self.root = node_to_delete
        else:
            if parent:
                if node_to_delete == parent.left_subtree:
                    parent.left_subtree = None
                elif node_to_delete == parent.right_subtree:
                    parent.right_subtree = None
            else:
                self.root = None


    def inorder_traversal(self, current_node):
        if current_node is None:
            return
        self.inorder_traversal(current_node.left_subtree)
        print(current_node.data)
        self.inorder_traversal(current_node.right_subtree)

    def level_order_traversal(self, root_node):
        list_of_nodes = []
        traversal_of_nodes = deque([root_node])
        while len(traversal_of_nodes) > 0:
            node = traversal_of_nodes.popleft()
            list_of_nodes.append(node.data)
            if node.left_subtree:
                traversal_of_nodes.append(node.left_subtree)
            if node.right_subtree:
                traversal_of_nodes.append(node.right_subtree)
        return list_of_nodes


tree = SBT()
tree.append(321)
tree.append(1)
tree.append(333)
tree.append(2)
tree.append(21)
tree.append(22)
tree.append(19)
tree.inorder_traversal(tree.root)
print(tree.level_order_traversal(tree.root))
node = tree.search_node(321)
print(node)
tree.delete(333)
tree.delete(321)
tree.delete(19)
tree.delete(2)
tree.inorder_traversal(tree.root)