
text = input("Enter the text: ")
pattern = input("Enter the pattern: ")

n = len(text)
m = len(pattern)

# Create LPS array
lps = [0] * m

length = 0
i = 1

while i < m:
    if pattern[i] == pattern[length]:
        length += 1
        lps[i] = length
        i += 1
    else:
        if length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

# KMP Pattern Searching
i = 0
j = 0
found = False

while i < n:
    if text[i] == pattern[j]:
        i += 1
        j += 1

    if j == m:
        print("Pattern found at index:", i - j)
        found = True
        j = lps[j - 1]

    elif i < n and text[i] != pattern[j]:
        if j != 0:
            j = lps[j - 1]
        else:
            i += 1

if not found:
    print("Pattern not found")
