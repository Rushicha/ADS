
class CuckooHashing:
    def __init__(self, size):
        self.size = size
        self.T1 = [None] * size
        self.T2 = [None] * size

    # First hash function
    def h1(self, key):
        return key % self.size

    # Second hash function
    def h2(self, key):
        return (key // self.size) % self.size

    # Insert key
    def insert(self, key):
        if self.search(key):
            print(key, "already exists")
            return

        current = key

        for i in range(2 * self.size):
            if i % 2 == 0:
                index = self.h1(current)
                current, self.T1[index] = self.T1[index], current
            else:
                index = self.h2(current)
                current, self.T2[index] = self.T2[index], current

            if current is None:
                print(key, "inserted successfully")
                return

        print("Insertion failed. Rehashing required.")

    # Search key
    def search(self, key):
        return (self.T1[self.h1(key)] == key or
                self.T2[self.h2(key)] == key)

    # Delete key
    def delete(self, key):
        if self.T1[self.h1(key)] == key:
            self.T1[self.h1(key)] = None
            print(key, "deleted successfully")
        elif self.T2[self.h2(key)] == key:
            self.T2[self.h2(key)] = None
            print(key, "deleted successfully")
        else:
            print(key, "not found")

    # Display tables in tabular format
    def display(self):
        print("\n{:<10} {:<15} {:<15}".format(
            "Index", "Table T1", "Table T2"))
        print("-" * 40)

        for i in range(self.size):
            a = self.T1[i]
            b = self.T2[i]

            if a is None:
                a = "Empty"
            if b is None:
                b = "Empty"

            print("{:<10} {:<15} {:<15}".format(i, a, b))


# Main program
ch = CuckooHashing(5)

# Insert keys
for key in [10, 20, 30, 40]:
    ch.insert(key)

# Display final tables
print("\nHash tables after insertion:")
ch.display()

# Search operation
key = 30
print("\nSearching", key, ":", 
      "Found" if ch.search(key) else "Not Found")

# Delete operation
ch.delete(20)

# Display tables after deletion
print("\nHash tables after deletion:")
ch.display()
