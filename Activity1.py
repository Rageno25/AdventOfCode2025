pos = 50  # starting position
zero_hits = 0

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        direction = line[0]
        amount = int(line[1:])

        if direction == "R":
            pos = (pos + amount) % 100
        else:  # L
            pos = (pos - amount) % 100

        if pos == 0:
            zero_hits += 1

print("Times dial ended on 0:", zero_hits)
