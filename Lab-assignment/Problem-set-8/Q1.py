def brute_force_match(text, pattern):
    t_c = 0
    print('Text:', text)
    print('Pattern:', pattern, '\n')
    for i in range(len(text) - len(pattern) + 1):
        print(f"Alignment: {i}")
        match = True
        for j in range(len(pattern)):
            t_c += 1
            print(f"Comparing text[{i + j}] vs pattern[{j}]", end=' ')
            if text[i + j] != pattern[j]:
                print("Mismatch")
                print("Shift by 1\n")
                match = False
                break
            print(f"Match")
        if match:
            print(f"Pattern found at index: {i}\n")
    return t_c

def brute_force_match_r21(text, pattern):
    t_c = 0
    print('Text:', text)
    print('Pattern:', pattern, '\n')
    for i in range(len(text) - len(pattern) + 1):
        print(f"Alignment: {i}")
        match = True
        for j in range(len(pattern) - 1, -1, -1):
            t_c += 1
            print(f"Comparing text[{i + j}] vs pattern[{j}]", end=' ')
            if text[i + j] != pattern[j]:
                print("Mismatch")
                print("Shift by 1\n")
                match = False
                break
            print(f"Match")
        if match:
            print(f"Pattern found at index: {i}\n")
    return t_c

t = "aaabaadaabaaa"
p = "aabaaa"

# print(f"Total comparisons = {brute_force_match(t, p)}")
# print(f"Total comparisons = {brute_force_match_r21(t, p)}")

def last_occurrence_table(pattern):
    occurrences = {}
    for i, c in enumerate(pattern):
        occurrences[c] = i
    return occurrences

def bad_character_match(text, pattern):
    t_c = 0
    print('Text:', text)
    print('Pattern:', pattern)
    occurrences = last_occurrence_table(pattern)
    print(f"Last occurrence table: {occurrences}\n")
    found = []
    i = 0
    while i < len(text) - len(pattern) + 1:
        print(f"Alignment at index: {i}")
        match = True
        for j in range(len(pattern) - 1, -1, -1):
            t_c += 1
            print(f"Comparing text[{i + j}] vs pattern[{j}]    '{text[i + j]}' vs '{pattern[j]}'    ", end=' ')
            if text[i + j] != pattern[j]:
                print("Mismatch")
                try:
                    last = occurrences[text[i + j]]
                except KeyError:
                    last = -1
                print(f"Shift by max(1, {j} - last({text[i + j]})) = max(1, {j} - ({last})) = {max(1, j - last)}\n")
                i += max(1, j - last)
                match = False
                break
            print(f"Match")
        if match:
            print(f"Pattern found at index: {i}\n")
            found.append(i)
            i += 1
    return t_c, found

t_c, found = bad_character_match(t, p)

print(f"Total comparisons = {t_c}, and found at index = {found}\n")