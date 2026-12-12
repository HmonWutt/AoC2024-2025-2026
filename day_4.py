def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n")
    return lines[:-1]


def find_barcode(line):
    for i in range(1, len(line) + 1):
        inst = ["?"] * i
        valid = True
        for j, ch in enumerate(line):
            if ch == "?":
                continue
            elif inst[j % i] == "?":
                inst[j % i] = ch
            elif inst[j % i] != ch:
                valid = False
                break
        if valid:
            return i


lines = read_file("input.txt")
instruction = 0
for line in lines:
    barcode_len = find_barcode(line)
    instruction += barcode_len

print("Part one: ", instruction)

line = "".join(lines)
print("Part two: ", find_barcode(line))
