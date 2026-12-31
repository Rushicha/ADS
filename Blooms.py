class BloomFilter:
    def __init__(self, size=30):
        self.size = size
        self.bit_array = [0] * size

    def hashes(self, item):
        h1 = sum(ord(c) for c in item) % self.size
        h2 = sum((i + 1) * ord(c) for i, c in enumerate(item)) % self.size
        h3 = (len(item) * ord(item[0])) % self.size
        return [h1, h2, h3]

    def insert(self, item):
        pos = self.hashes(item)
        for p in pos:
            self.bit_array[p] = 1
        print(f"Inserted: {item}")
        print(f"Bit positions: {pos}")

    def search(self, item):
        if all(self.bit_array[p] for p in self.hashes(item)):
            return "Possibly present"
        return "Definitely not present"

if __name__ == "__main__":
    bf = BloomFilter(30)
    for w in ["mango", "orange", "papaya"]:
        bf.insert(w)
    print("\nBloom Filter Bit Array:")
    print(bf.bit_array)
    print()
    for w in ["mango", "papaya", "kiwi", "cherry"]:
        print(f"{w}: {bf.search(w)}")