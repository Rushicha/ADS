RED, BLACK = "RED", "BLACK"


class Node:
    def __init__(self, key, color=RED, nil=None):
        self.key = key
        self.color = color
        self.left = nil
        self.right = nil
        self.parent = nil


class RedBlackTree:
    def __init__(self):
        # One shared NIL leaf node, always BLACK (property 3)
        self.NIL = Node(None, BLACK)
        self.root = self.NIL

    # ---------- Rotations ----------
    def left_rotate(self, x):
        y = x.right                 # y is promoted
        x.right = y.left            # y's left subtree becomes x's right
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x                  # x becomes y's left child
        x.parent = y

    def right_rotate(self, x):
        y = x.left                  # y is promoted
        x.left = y.right            # y's right subtree becomes x's left
        if y.right != self.NIL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x                 # x becomes y's right child
        x.parent = y

    # ---------- Insertion ----------
    def insert(self, key):
        node = Node(key, RED, self.NIL)      # new node is always RED
        parent, cur = self.NIL, self.root
        while cur != self.NIL:               # normal BST placement
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        node.parent = parent
        if parent == self.NIL:
            self.root = node
        elif key < parent.key:
            parent.left = node
        else:
            parent.right = node
        self._fix_insert(node)

    def _fix_insert(self, z):
        while z.parent.color == RED:
            if z.parent == z.parent.parent.left:
                uncle = z.parent.parent.right
                if uncle.color == RED:                  # Case 1: recolor
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:             # Case 2: left-rotate
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = BLACK              # Case 3: right-rotate
                    z.parent.parent.color = RED
                    self.right_rotate(z.parent.parent)
            else:
                uncle = z.parent.parent.left
                if uncle.color == RED:
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.left_rotate(z.parent.parent)
        self.root.color = BLACK                         # root is always BLACK

    # ---------- Search ----------
    def search(self, key):
        cur = self.root
        while cur != self.NIL:
            if key == cur.key:
                return cur
            cur = cur.left if key < cur.key else cur.right
        return None

    # ---------- Display ----------
    def inorder(self, node=None, first=True):
        if first:
            node = self.root
        if node == self.NIL:
            return []
        return (self.inorder(node.left, False)
                + [(node.key, node.color)]
                + self.inorder(node.right, False))

    def print_tree(self, node=None, indent="", last=True, first=True):
        if first:
            node = self.root
        if node == self.NIL:
            return
        print(indent + ("└── " if last else "├── ") + f"{node.key} ({node.color})")
        indent += "    " if last else "│   "
        self.print_tree(node.left, indent, False, False)
        self.print_tree(node.right, indent, True, False)


if __name__ == "__main__":
    tree = RedBlackTree()
    keys = [10, 20, 30, 15, 25, 5, 1]       # change these to your own keys
    for k in keys:
        tree.insert(k)
        print(f"\nAfter inserting {k}:")
        tree.print_tree()

    print("\nIn-order traversal (key, color):")
    print(tree.inorder())

    for target in (15, 99):                  # one present key, one absent key
        found = tree.search(target)
        print(f"Search {target}:", f"found ({found.color})" if found else "not found")