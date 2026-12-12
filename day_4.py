line = "o??v???y"
input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
lines = input.split("\n")


def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n")
    return lines[:-1]


lines = read_file("input.txt")
instruction = 0
for line in lines:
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
            instruction += i
            break
print(instruction)
lines = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""
instruction = 0
line = "".join(lines.split("\n"))
lines = read_file("input.txt")
line = "".join(lines)
# print(line)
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
        instruction += i
        break
print(instruction)
