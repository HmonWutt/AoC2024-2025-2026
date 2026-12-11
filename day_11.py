input = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""


def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n")
    return lines[:-1]


acc = 2026
input = read_file("input.txt")
for line in input:
    line = line.split("=")[1]

    if "if" in line:
        line = line + " else acc"

    acc = int(eval(line))

print(acc)
