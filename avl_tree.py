"""Experiment 10: AVL Tree based Employee Record Management System."""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node else 0


def balance(node):
    """Balance factor = height(left subtree) - height(right subtree)."""
    return height(node.left) - height(node.right) if node else 0


def update(node):
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(z):
    y = z.left
    z.left = y.right
    y.right = z
    update(z)
    update(y)
    return y


def rotate_left(z):
    y = z.right
    z.right = y.left
    y.left = z
    update(z)
    update(y)
    return y


class AVLTree:
    def __init__(self):
        self.root = None

    def draw(self):
        """Print the tree with the root at the top."""
        order = []

        def walk(node, depth):          # in-order gives the column of each node
            if node:
                walk(node.left, depth + 1)
                order.append((node, depth))
                walk(node.right, depth + 1)

        walk(self.root, 0)
        col = {node: 4 * i + 2 for i, (node, _) in enumerate(order)}
        for level in range(height(self.root)):
            nodes = [n for n, d in order if d == level]
            row = [" "] * (4 * len(order) + 4)
            links = row[:]
            for n in nodes:
                text = str(n.key)
                row[col[n]:col[n] + len(text)] = text
                if n.left:
                    links[(col[n] + col[n.left]) // 2] = "/"
                if n.right:
                    links[(col[n] + col[n.right]) // 2 + 1] = "\\"
            print("".join(row).rstrip())
            if "".join(links).strip():
                print("".join(links).rstrip())

    def insert(self, key):
        path = []
        parent, current = None, self.root
        while current:
            if key == current.key:
                print(f"Employee ID {key} already exists.")
                return
            path.append(current)
            current = current.left if key < current.key else current.right

        node = Node(key)
        if not path:
            self.root = node
        elif key < path[-1].key:
            path[-1].left = node
        else:
            path[-1].right = node
        for n in reversed(path):
            update(n)

        print("Tree after insertion:")
        self.draw()

        # check ancestors from the lowest upwards
        for i in range(len(path) - 1, -1, -1):
            z = path[i]
            update(z)
            if abs(balance(z)) <= 1:
                continue
            parent = path[i - 1] if i > 0 else None
            self.rebalance(z, parent)

    def attach(self, parent, old, new):
        if parent is None:
            self.root = new
        elif parent.left is old:
            parent.left = new
        else:
            parent.right = new

    def rebalance(self, z, parent):
        bf = balance(z)
        if bf > 1:
            kind = "LL" if balance(z.left) >= 0 else "LR"
        else:
            kind = "RR" if balance(z.right) <= 0 else "RL"
        print(f"\nImbalance at node {z.key} (BF = {bf}): {kind} case")

        if kind == "LR":
            print(f"Step 1: left rotation at {z.left.key}")
            z.left = rotate_left(z.left)
            update(z)
            self.draw()
        if kind == "RL":
            print(f"Step 1: right rotation at {z.right.key}")
            z.right = rotate_right(z.right)
            update(z)
            self.draw()

        right = kind in ("LL", "LR")
        print(f"{'Right' if right else 'Left'} rotation at {z.key}")
        new_root = rotate_right(z) if right else rotate_left(z)
        self.attach(parent, z, new_root)
        print("Tree after rotation:")
        self.draw()

    def balance_factors(self):
        rows = []

        def walk(node):
            if node:
                walk(node.left)
                rows.append(f"  {node.key:>3}   {height(node.left):>6}   "
                            f"{height(node.right):>7}   {balance(node):>3}")
                walk(node.right)

        walk(self.root)
        print("\nBalance factors:")
        print("  ID   Left ht   Right ht    BF")
        print("\n".join(rows))

    def search(self, key):
        path, current = [], self.root
        while current:
            path.append(str(current.key))
            if key == current.key:
                print(f"Path: {' -> '.join(path)}")
                print(f"Employee ID {key} FOUND after {len(path)} comparisons.")
                return True
            side = "left" if key < current.key else "right"
            print(f"Compare {key} with {current.key}: go {side}")
            current = current.left if key < current.key else current.right
        print(f"Employee ID {key} NOT FOUND.")
        return False


def heading(text):
    print(f"\n{'=' * 45}\n{text}\n{'=' * 45}")


def main():
    tree = AVLTree()
    for step, key in enumerate([10, 20, 30, 15, 25, 5, 35], 1):
        heading(f"Step {step}: Insert Employee ID {key}")
        tree.insert(key)
        tree.balance_factors()

    heading("Search Employee ID 25")
    tree.search(25)


if __name__ == "__main__":
    main()
