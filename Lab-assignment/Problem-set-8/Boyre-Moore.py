def bad_char_rule(p):
    """
    Preprocesses the pattern to create bad character table.
    Returns a dictionary mapping each character to its rightmost position.
    """
    bad_char = {}
    for i, c in enumerate(pattern):
        bad_char[c] = i
    return bad_char

def good_suffix_rule(p):
    """
    Preprocesses the pattern to create good suffix table.
    Returns an array where shift[i] indicates how far to shift when mismatch occurs at i.
    """
    m = len(p)
    shift = [0] * m
    border = [0] * (m + 1)
    i = m
    j = m + 1
    border[i] = j
    while i > 0:
        while j <= m and p[i - 1] != p[j - 1]:
            if shift[j - 1] == 0:
                shift[j - 1] = j - i
            j = border[j]
        i -= 1
        j -= 1
        border[i] = j
    j = border[0]
    for i in range(m):
        if shift[i] == 0:
            shift[i] = j
        if i == j:
            j = border[j]
    return shift

def bad_character_search(t, p):
    """Search using only bad character rule."""
    n = len(t)
    m = len(p)
    matches = []
    comparisons = 0
    bad_char = bad_char_rule(p)
    shift = 0
    while shift <= n - m:
        j = m - 1
        while j >= 0 and p[j] == t[shift + j]:
            comparisons += 1
            j -= 1
        if j < 0:
            matches.append(shift)
            shift += 1
        else:
            comparisons += 1
            bad_char_shift = j - bad_char.get(t[shift + j], -1)
            shift += max(1, bad_char_shift)
    return matches, comparisons

def good_suffix_search(t, p):
    """Search using only good suffix rule."""
    n = len(t)
    m = len(p)
    matches = []
    comparisons = 0
    shift_table = good_suffix_rule(p)
    shift = 0
    while shift <= n - m:
        j = m - 1
        while j >= 0 and p[j] == t[shift + j]:
            comparisons += 1
            j -= 1
        if j < 0:
            matches.append(shift)
            shift += shift_table[0]
        else:
            comparisons += 1
            shift += shift_table[j]
    return matches, comparisons

def boyer_moore_search(t, p):
    """Boyer-Moore Algorithm."""
    n = len(t)
    m = len(p)
    matches = []
    comparisons = 0
    bad_char = bad_char_rule(p)
    shift_table = good_suffix_rule(p)
    shift = 0
    while shift <= n - m:
        j = m - 1
        while j >= 0 and p[j] == t[shift + j]:
            comparisons += 1
            j -= 1
        if j < 0:
            matches.append(shift)
            shift += shift_table[0]
        else:
            comparisons += 1
            bad_char_shift = j - bad_char.get(t[shift + j], -1)
            good_suffix_shift = shift_table[j]
            shift += max(bad_char_shift, good_suffix_shift, 1)
    return matches, comparisons

# Test the implementations
text = "ABAAABCDABCDABDEABCD"
pattern = "ABCD"

print(f"Text: {text}")
print(f"Pattern: {pattern}\n")

print("Bad Character Rule only:")
matches, comparisons = bad_character_search(text, pattern)
print(f"Matches at positions: {matches}")
print(f"Comparisons: {comparisons}\n")

print("Good Suffix Rule only:")
matches, comparisons = good_suffix_search(text, pattern)
print(f"Matches at positions: {matches}")
print(f"Comparisons: {comparisons}\n")

print("Combined (Boyer-Moore):")
matches, comparisons = boyer_moore_search(text, pattern)
print(f"Matches at positions: {matches}")
print(f"Comparisons: {comparisons}")
