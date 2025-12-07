import re

clean_list = []

with open("activity3/input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        cleaned = re.sub(r"-.*$", "", line)
        clean_list.append(cleaned)

total = 0

def best12(s):
    k = 12                     # exactly 12 digits must remain
    remove = len(s) - k        # how many digits we can remove
    stack = []

    for ch in s:
        while remove > 0 and stack and stack[-1] < ch:
            stack.pop()
            remove -= 1
        stack.append(ch)

    return int("".join(stack[:k]))

for s in clean_list:
    total += best12(s)

print("Total:", total)
