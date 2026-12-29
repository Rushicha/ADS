# =====================================================
# Product Dictionary using Hash Table
# Collision Resolution: Double Hashing
# =====================================================

# Product details
products = [
    [101, "Laptop", "Electronics", 55000, 10],
    [111, "Mobile", "Electronics", 25000, 20],
    [121, "Headphones", "Accessories", 2000, 30],
    [132, "Keyboard", "Accessories", 1500, 25],
    [142, "Mouse", "Accessories", 800, 40],
    [152, "Monitor", "Electronics", 12000, 15],
    [162, "Printer", "Electronics", 9000, 12],
    [172, "Webcam", "Accessories", 3000, 18],
    [182, "Tablet", "Electronics", 18000, 14],
    [192, "Speaker", "Audio", 5000, 22]
]


# -----------------------------------------------------
# Prime number checking
# -----------------------------------------------------

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


# -----------------------------------------------------
# Find next prime number
# -----------------------------------------------------

def next_prime(n):
    while not is_prime(n):
        n += 1

    return n


# -----------------------------------------------------
# Hash Table variables
# -----------------------------------------------------

size = 13
table = [None] * size

# R must be prime and smaller than size
R = 11


# -----------------------------------------------------
# Double Hashing Insert
# -----------------------------------------------------

def insert(product):
    global table

    key = product[0]

    h1 = key % size
    h2 = R - (key % R)

    print("\nProduct ID:", key)
    print("Initial position:", h1)

    for i in range(size):

        index = (h1 + i // h2) % size

        print("Checking:", index)

        if table[index] is None or table[index] == "DELETED":

            table[index] = product

            print("Inserted at:", index)
            return


# -----------------------------------------------------
# Display Hash Table
# -----------------------------------------------------

def display():
    print("\n")
    print("=" * 80)
    print("HASH TABLE")
    print("=" * 80)

    print("Index\tID\tName\t\tCategory\tPrice\tQuantity")

    for i in range(size):

        if table[i] is None:
            print(i, "\tEMPTY")

        elif table[i] == "DELETED":
            print(i, "\tDELETED")

        else:
            p = table[i]

            print(
                i, "\t",
                p[0], "\t",
                p[1], "\t\t",
                p[2], "\t",
                p[3], "\t",
                p[4]
            )


# -----------------------------------------------------
# Load Factor
# -----------------------------------------------------

def load_factor():

    count = 0

    for item in table:
        if item is not None and item != "DELETED":
            count += 1

    return count / size


# -----------------------------------------------------
# Rehashing
# -----------------------------------------------------

def rehash():

    global table, size, R

    old_table = table
    old_size = size

    size = next_prime(size * 2)

    table = [None] * size

    R = size - 1

    while not is_prime(R):
        R -= 1

    print("\n")
    print("=" * 50)
    print("REHASHING")
    print("=" * 50)

    print("Old Size:", old_size)
    print("New Size:", size)
    print("New R:", R)

    print("\nPositions after rehashing:")

    for product in old_table:

        if product is not None and product != "DELETED":

            key = product[0]

            h1 = key % size
            h2 = R - (key % R)

            for i in range(size):

                index = (h1 + i // h2) % size

                if table[index] is None:
                    table[index] = product

                    print(
                        "Product ID",
                        key,
                        "-> position",
                        index
                    )

                    break


# -----------------------------------------------------
# Search Product
# -----------------------------------------------------

def search(key):

    h1 = key % size
    h2 = R - (key % R)

    print("\n")
    print("=" * 50)
    print("SEARCH")
    print("=" * 50)

    print("Product ID:", key)
    print("Initial position:", h1)

    probes = 0

    for i in range(size):

        index = (h1 + i // h2) % size

        probes += 1

        print("Checking position:", index)

        if table[index] is None:
            print("Product not found")
            return

        if table[index] != "DELETED" and table[index][0] == key:

            print("Product found!")
            print("Final location:", index)
            print("Number of probes:", probes)

            print("\nProduct Details:")
            print("Name:", table[index][1])
            print("Category:", table[index][2])
            print("Price:", table[index][3])
            print("Quantity:", table[index][4])

            return

    print("Product not found")


# -----------------------------------------------------
# Delete Product
# -----------------------------------------------------

def delete(key):

    h1 = key % size
    h2 = R - (key % R)

    print("\n")
    print("=" * 50)
    print("DELETE")
    print("=" * 50)

    for i in range(size):

        index = (h1 + i // h2) % size

        if table[index] is None:
            print("Product not found")
            return

        if table[index] != "DELETED" and table[index][0] == key:

            table[index] = "DELETED"

            print("Product ID deleted:", key)
            print("Location:", index)
            print("Status: DELETED")

            return

    print("Product not found")


# =====================================================
# MAIN PROGRAM
# =====================================================

print("PRODUCT DICTIONARY USING HASH TABLE")
print("Initial Table Size:", size)
print("R:", R)


# -----------------------------------------------------
# Insert Products
# -----------------------------------------------------

for product in products:

    # Check load factor before inserting
    if load_factor() > 0.70:
        rehash()

    insert(product)


# -----------------------------------------------------
# Display Hash Table
# -----------------------------------------------------

display()


# -----------------------------------------------------
# Display Load Factor
# -----------------------------------------------------

print("\nLoad Factor:", round(load_factor(), 2))


# -----------------------------------------------------
# Search Product 152
# -----------------------------------------------------

search(152)


# -----------------------------------------------------
# Delete Product 121
# -----------------------------------------------------

delete(121)


# -----------------------------------------------------
# Display table after deletion
# -----------------------------------------------------

print("\nHASH TABLE AFTER DELETION")

display()