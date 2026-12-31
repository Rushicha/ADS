END = "#"   # special key that marks the end of a word


class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        print(f"\nInserting '{word}':")
        cur = self.root
        built = ""
        for ch in word:
            where = built if built else "root"
            if ch in cur:
                print(f"  '{ch}' already present after '{where}', following it")
            else:
                print(f"  '{ch}' missing after '{where}', adding branch")
                cur[ch] = {}
            cur = cur[ch]
            built += ch
        cur[END] = True
        print(f"  Word '{word}' stored (end marker set)")

    def _walk(self, text):
        cur = self.root
        built = ""
        for ch in text:
            where = built if built else "root"
            if ch not in cur:
                print(f"  '{ch}' NOT found after '{where}'")
                return None
            print(f"  '{ch}' found after '{where}'")
            cur = cur[ch]
            built += ch
        return cur

    def search(self, word):
        print(f"\nSearching for '{word}':")
        node = self._walk(word)
        if node is None:
            print("  Result: Not Found (path breaks)")
            return False
        if END in node:
            print("  Result: Found (path exists and a word ends here)")
            return True
        print(f"  Result: Not Found (path exists but '{word}' is only a prefix)")
        return False

    def starts_with(self, prefix):
        print(f"\nChecking prefix '{prefix}':")
        node = self._walk(prefix)
        if node is None:
            print("  Result: No word starts with this prefix")
            return False
        print("  Result: Prefix exists in the Trie")
        return True

    def all_words(self):
        out = []
        self._collect(self.root, "", out)
        return out

    def _collect(self, node, built, out):
        if END in node:
            out.append(built)
        for ch in sorted(k for k in node if k != END):
            self._collect(node[ch], built + ch, out)

    def words_with_prefix(self, prefix):
        print(f"\nCollecting words with prefix '{prefix}':")
        node = self._walk(prefix)
        if node is None:
            return []
        found = []
        self._dfs(node, prefix, found, depth=1)
        return found

    def _dfs(self, node, built, found, depth):
        pad = "  " * depth
        if END in node:
            print(f"{pad}Word found: '{built}'")
            found.append(built)
        for ch in sorted(k for k in node if k != END):
            print(f"{pad}Visiting child '{ch}' -> '{built + ch}'")
            self._dfs(node[ch], built + ch, found, depth + 1)

if __name__ == "__main__":
    trie = Trie()

    print("=== STEP 1: Inserting words ===")
    for w in ["car", "card", "care", "cat", "dog", "dot"]:
        trie.insert(w)

    print("\n=== STEP 2: List of words stored ===")
    print(", ".join(trie.all_words()))

    print("\n=== STEP 3: Search operation ===")
    trie.search("care")
    trie.search("ca")

    print("\n=== STEP 4: Prefix operation ===")
    trie.starts_with("do")
    trie.starts_with("xy")

    print("\n=== STEP 5: Words starting with 'car' ===")
    result = trie.words_with_prefix("car")
    print("\nResult:", ", ".join(result))