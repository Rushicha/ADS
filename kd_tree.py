"""Experiment 11: 2D KD Tree based Residential Location Management System."""

AXIS = ("X", "Y")


class Node:
    def __init__(self, point):
        self.point = point
        self.left = None
        self.right = None


class KDTree:
    def __init__(self):
        self.root = None

    def insert(self, point):
        print(f"\nInsert {point}")
        if self.root is None:
            self.root = Node(point)
            print("  Tree is empty, so it becomes the root")
            return
        current, depth = self.root, 0
        while True:
            if point == current.point:
                print("  Location already registered")
                return
            axis = depth % 2                  # 0 = X, 1 = Y
            smaller = point[axis] < current.point[axis]
            side = "left" if smaller else "right"   # equal values go right
            sign = "<" if smaller else ">="
            print(f"  At {current.point}, compare {AXIS[axis]}: "
                  f"{point[axis]} {sign} {current.point[axis]}, go {side}")
            child = getattr(current, side)
            if child is None:
                setattr(current, side, Node(point))
                print(f"  Placed as {side} child of {current.point}")
                return
            current, depth = child, depth + 1

    def search(self, point):
        print(f"Searching for {point}")
        current, depth, count = self.root, 0, 0
        while current:
            count += 1
            if point == current.point:
                print(f"  Node {count}: {current.point} matches")
                return True, count
            axis = depth % 2
            smaller = point[axis] < current.point[axis]
            side = "left" if smaller else "right"
            sign = "<" if smaller else ">="
            print(f"  Node {count}: {current.point} is not a match. "
                  f"Compare {AXIS[axis]}: {point[axis]} {sign} "
                  f"{current.point[axis]}, go {side}")
            current, depth = getattr(current, side), depth + 1
        print("  Reached an empty (NULL) child")
        return False, count

    def display(self, node=None, depth=0, prefix="", label="Root"):
        node = node or self.root
        print(f"{prefix}{label}: {node.point} [splits on {AXIS[depth % 2]}]")
        for name, child in (("L", node.left), ("R", node.right)):
            if child:
                self.display(child, depth + 1, prefix + "    ", name)


def heading(text):
    print(f"\n{'=' * 50}\n{text}\n{'=' * 50}")


def main():
    points = [(30, 40), (5, 25), (70, 70), (10, 12),
              (50, 30), (35, 45), (80, 90)]
    query = (35, 40)
    tree = KDTree()

    heading("1. Construction")
    for p in points:
        tree.insert(p)

    heading("2. Search for (35, 40)")
    found, count = tree.search(query)
    print(f"\nNodes compared: {count}")

    heading("3. Final KD Tree and Result")
    tree.display()
    status = "EXISTS" if found else "DOES NOT EXIST"
    print(f"\nResult: location {query} {status} in the database.")


if __name__ == "__main__":
    main()
