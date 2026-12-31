"""Knuth-Morris-Pratt (KMP) Pattern Matching"""


def build_lps(pattern):
    """LPS[i] = length of the longest proper prefix of pattern[0..i]
    which is also a suffix of pattern[0..i]."""
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    lps = build_lps(pattern)
    print("Pattern :", " ".join(pattern))
    print("Index   :", " ".join(str(k) for k in range(m)))
    print("LPS     :", " ".join(str(v) for v in lps), "\n")

    positions = []
    comparisons = 0
    i = j = 0                               # i -> text, j -> pattern

    while i < n:
        comparisons += 1
        ok = text[i] == pattern[j]
        print(f"Compare text[{i}]='{text[i]}' with pattern[{j}]='{pattern[j]}' "
              f"-> {'Match' if ok else 'Mismatch'}")
        if ok:
            i += 1
            j += 1
            if j == m:
                print(f"  >>> Pattern found at index {i - j}")
                positions.append(i - j)
                j = lps[j - 1]
                print(f"  Continue with j = lps[{m - 1}] = {j}")
        else:
            if j != 0:
                old = j
                j = lps[j - 1]
                print(f"  Mismatch: j = lps[{old - 1}] = {j} (i stays {i})")
            else:
                i += 1

    return positions, comparisons


if __name__ == "__main__":
    text = "ATGCGATGACCTGATGCGATG"
    pattern = "TGATG"

    positions, total = kmp_search(text, pattern)
    print("\n" + "=" * 50)
    print("Text    :", text)
    print("Pattern :", pattern)
    print("Pattern found at positions (0-based):", positions)
    print("Total character comparisons:", total)