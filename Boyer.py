"""Boyer-Moore Pattern Matching (Bad Character Heuristic)"""


def bad_char_table(pattern):
    """Last occurrence of each character in the pattern."""
    return {ch: i for i, ch in enumerate(pattern)}


def boyer_moore(text, pattern):
    n, m = len(text), len(pattern)
    last = bad_char_table(pattern)
    print("Bad Character Table (last index of each char):")
    print(" ", last, "\n")

    positions = []
    comparisons = 0
    s = 0                                   # current shift

    while s <= n - m:
        print(f"Shift {s}: pattern aligned at text index {s}")
        j = m - 1                           # start from rightmost character
        while j >= 0:
            comparisons += 1
            ok = pattern[j] == text[s + j]
            print(f"  Compare pattern[{j}]='{pattern[j]}' with "
                  f"text[{s + j}]='{text[s + j]}' -> {'Match' if ok else 'Mismatch'}")
            if not ok:
                break
            j -= 1

        if j < 0:                           # full match
            print(f"  >>> Pattern found at index {s}")
            positions.append(s)
            if s + m < n:
                shift = m - last.get(text[s + m], -1)
            else:
                shift = 1
        else:                               # mismatch -> bad character rule
            bad = text[s + j]
            lo = last.get(bad, -1)
            shift = max(1, j - lo)
            print(f"  Bad character '{bad}' (last occurrence in pattern: {lo}) "
                  f"-> shift = max(1, {j} - {lo}) = {shift}")
        s += shift
        print()

    return positions, comparisons


if __name__ == "__main__":
    text = "DATA STRUCTURES AND ALGORITHMS ARE IMPORTANT IN COMPUTER SCIENCE"
    pattern = "ALGORITHM"

    positions, total = boyer_moore(text, pattern)
    print("=" * 50)
    print("Text    :", text)
    print("Pattern :", pattern)
    if positions:
        print("Pattern is PRESENT at positions (0-based):", positions)
    else:
        print("Pattern is NOT present in the text")
    print("Total character comparisons:", total)