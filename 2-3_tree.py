
class Node:
    def __init__(self):
        self.keys = []
        self.children = []

    def is_leaf(self):
        return len(self.children) == 0


class TwoThreeTree:
    def __init__(self):
        self.root = None

    # INSERTION
    def insert(self, key):
        if self.root is None:
            self.root = Node()
            self.root.keys = [key]
            return

        promoted, right = self._insert(self.root, key)

        if promoted is not None:
            new_root = Node()
            new_root.keys = [promoted]
            new_root.children = [self.root, right]
            self.root = new_root

    def _insert(self, node, key):
        if key in node.keys:
            return None, None

        if node.is_leaf():
            node.keys.append(key)
            node.keys.sort()
        else:
            if key < node.keys[0]:
                index = 0
            elif len(node.keys) == 1 or key < node.keys[1]:
                index = 1
            else:
                index = 2

            promoted, right = self._insert(
                node.children[index], key
            )

            if promoted is not None:
                node.keys.insert(index, promoted)
                node.children.insert(index + 1, right)

        if len(node.keys) == 3:
            middle = node.keys[1]

            left = Node()
            right = Node()

            left.keys = [node.keys[0]]
            right.keys = [node.keys[2]]

            if not node.is_leaf():
                left.children = node.children[:2]
                right.children = node.children[2:]

            node.keys = [middle]
            node.children = left.children

            return middle, right

        return None, None

    def search(self, key):
        node = self.root

        while node:
            if key in node.keys:
                return True

            if key < node.keys[0]:
                index = 0
            elif len(node.keys) == 1 or key < node.keys[1]:
                index = 1
            else:
                index = 2

            if node.is_leaf():
                return False

            node = node.children[index]

        return False

    def display(self):
        result = []

        def inorder(node):
            if node is None:
                return

            for i in range(len(node.keys)):
                if not node.is_leaf():
                    inorder(node.children[i])

                result.append(node.keys[i])

            if not node.is_leaf():
                inorder(node.children[-1])

        inorder(self.root)
        print("Inorder Traversal:", result)

tree = TwoThreeTree()

values = [40, 20, 60, 10, 30, 50, 70]

for value in values:
    tree.insert(value)

print("2-3 Tree Created Successfully")

tree.display()

# SEARCH
key = 30

if tree.search(key):
    print(key, "Found in Tree")
else:
    print(key, "Not Found in Tree")
