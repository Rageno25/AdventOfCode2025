import re

clean_list = []

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        cleaned = re.sub(r"-.*$", "", line)
        clean_list.append(cleaned)

tick_counter = 0
pos = 50   # starting position

def calc_value(move):
    global pos, tick_counter

    direction = move[0]
    amount = int(move[1:])

    if direction == "R":
        pos = (pos + amount) % 100
    else:
        pos = (pos - amount) % 100

    if pos == 0:
        tick_counter += 1


for move in clean_list:
    calc_value(move)

print("Output:", tick_counter)
