"""Brute-Force Pattern Matching"""

def brute_force(text, pattern):
    n, m = len(text), len(pattern)
    positions = []
    comparisons = 0

    for i in range(n - m + 1):      
        print(f"\nShift {i}: aligning pattern at text index {i}")
        j = 0
        while j < m:
            comparisons += 1
            ok = text[i + j] == pattern[j]
            print(f"  Compare text[{i + j}]='{text[i + j]}' with "
                  f"pattern[{j}]='{pattern[j]}' -> {'Match' if ok else 'Mismatch'}")
            if not ok:
                break
            j += 1
        if j == m:
            print(f"  >>> Pattern found at index {i}")
            positions.append(i)

    return positions, comparisons


if __name__ == "__main__":
    text = "DATA STRUCTURES ARE IMPORTANT. DATA STRUCTURES HELP IN PROBLEM SOLVING."
    pattern = "DATA"

    positions, total = brute_force(text, pattern)
    print("\n" + "=" * 50)
    print("Text    :", text)
    print("Pattern :", pattern)
    print("Occurrences at positions (0-based):", positions)
    print("Total character comparisons:", total)