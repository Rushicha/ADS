"""Experiment 9: Skip List based Student Record Management System."""
import random

MAX_LEVEL = 3      # levels 0..3
P = 0.5            # probability of promoting a node one level up
SEED = 9           # fixed seed: same level structure on every run


class Node:
    def __init__(self, prn, level):
        self.prn = prn
        self.forward = [None] * (level + 1)   # one link per level


def name(node):
    if node is None:
        return "NIL"
    return "HEAD" if node.prn is None else str(node.prn)


class SkipList:
    def __init__(self):
        self.head = Node(None, MAX_LEVEL)
        self.level = 0                        # highest level in use

    def random_level(self):
        level = 0
        while level < MAX_LEVEL and random.random() < P:
            level += 1
        return level

    def find_predecessors(self, prn):
        """Last node before prn on every level."""
        update = [self.head] * (MAX_LEVEL + 1)
        current = self.head
        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].prn < prn:
                current = current.forward[i]
            update[i] = current
        return update

    def insert(self, prn, show=False):
        update = self.find_predecessors(prn)
        nxt = update[0].forward[0]
        if nxt and nxt.prn == prn:
            print(f"PRN {prn} already exists.")
            return
        level = self.random_level()
        self.level = max(self.level, level)
        node = Node(prn, level)
        for i in range(level + 1):
            node.forward[i] = update[i].forward[i]
            update[i].forward[i] = node
        print(f"Inserted PRN {prn} with levels 0 to {level}")
        if show:
            for i in range(level, -1, -1):
                print(f"  Level {i}: {name(update[i])} -> {prn} -> "
                      f"{name(node.forward[i])}")

    def search(self, prn):
        print(f"Searching for PRN {prn}")
        current = self.head
        for i in range(self.level, -1, -1):
            path = [name(current)]
            while current.forward[i] and current.forward[i].prn <= prn:
                current = current.forward[i]
                path.append(name(current))
            print(f"  Level {i}: {' -> '.join(path)}")
            if current.prn == prn:
                print(f"PRN {prn} FOUND at level {i}.")
                return True
        print(f"PRN {prn} NOT FOUND.")
        return False

    def delete(self, prn):
        update = self.find_predecessors(prn)
        target = update[0].forward[0]
        if target is None or target.prn != prn:
            print(f"PRN {prn} not found, nothing deleted.")
            return
        print(f"Deleting PRN {prn}")
        for i in range(len(target.forward) - 1, -1, -1):
            update[i].forward[i] = target.forward[i]
            print(f"  Level {i}: {name(update[i])} -> {name(target.forward[i])}")
        while self.level > 0 and self.head.forward[self.level] is None:
            self.level -= 1
        print(f"PRN {prn} deleted successfully.")

    def display(self, title):
        print(f"\n{title}")
        bottom = []                            # all PRNs in order (level 0)
        node = self.head.forward[0]
        while node:
            bottom.append(node)
            node = node.forward[0]
        for i in range(self.level, -1, -1):
            row = f"Level {i}: HEAD"
            for n in bottom:
                row += f"---{n.prn}" if len(n.forward) > i else "-----"
            print(row + "---NIL")


def heading(text):
    print(f"\n{'=' * 55}\n{text}\n{'=' * 55}")


def main():
    random.seed(SEED)
    students = SkipList()

    heading("1. CONSTRUCTION")
    for prn in [10, 20, 30, 40, 50, 60, 70]:
        students.insert(prn)
    students.display("Skip List after construction:")

    heading("2. INSERTION OF PRN 35")
    students.insert(35, show=True)
    students.display("Skip List after insertion:")

    heading("3. SEARCHING FOR PRN 50")
    students.search(50)
    students.display("Skip List after searching (unchanged):")

    heading("4. DELETION OF PRN 30")
    students.delete(30)
    students.display("Final Skip List after deletion:")


if __name__ == "__main__":
    main()
