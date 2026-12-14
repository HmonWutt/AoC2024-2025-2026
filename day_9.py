from collections import Counter

input = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""


def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n")
    return lines[:-1]


board = read_file("input.txt")
new_board = []
for row in board:
    new_row = []
    for col in row:
        new_row.append(col)
    new_board.append(new_row)
print(new_board)


def find_trace_pattern(x, y, board):
    x_limit = len(board)
    y_limit = len(board[0])
    if x == 0 and y == 0:
        return ["F"]
    if x == 0 and y == y_limit - 1:
        return ["7"]
    if x == x_limit - 1 and y == y_limit - 1:
        return ["J"]
    if x == x_limit - 1 and y == 0:
        return ["L"]
    options = {"F", "L", "7", "|", "J", "-"}
    if y == 0:
        options.discard("7")
        options.discard("J")
        options.discard("-")
    if y == y_limit - 1:
        options.discard("F")
        options.discard("L")
        options.discard("-")
    if x == 0:
        options.discard("L")
        options.discard("J")
        options.discard("|")
    if x == x_limit - 1:
        options.discard("F")
        options.discard("7")
        options.discard("|")
    x_up = x - 1
    x_down = x + 1
    left = y - 1
    right = y + 1
    if x_up >= 0:
        if board[x_up][y] == "7" or board[x_up][y] == "F":
            options.discard("7")
            options.discard("F")
            options.discard("-")
        if board[x_up][y] == "-":
            options.discard("|")
            options.discard("J")
            options.discard("L")
        if board[x_up][y] == "L" or board[x_up][y] == "J":
            options.discard("L")
            options.discard("J")
            options.discard("|")
        if board[x_up][y] == "#":
            options.discard("|")
            options.discard("J")
            options.discard("L")
        if board[x_up][y] == "|":
            options.discard("F")
            options.discard("7")
            options.discard("-")
    if x_down < x_limit:
        if board[x_down][y] == "#":
            options.discard("|")
            options.discard("F")
            options.discard("7")
        if board[x_down][y] == "-":
            options.discard("|")
            options.discard("F")
            options.discard("7")
        if board[x_down][y] == "7" or board[x_down][y] == "F":
            options.discard("7")
            options.discard("F")
            options.discard("|")
        if board[x_down][y] == "L" or board[x_down][y] == "J":
            options.discard("L")
            options.discard("J")
            options.discard("-")
        if board[x_down][y] == "|":
            options.discard("J")
            options.discard("-")
            options.discard("L")
    if left >= 0:
        if board[x][left] == "-":
            options.discard("F")
            options.discard("|")
            options.discard("L")

        if board[x][left] == "#":
            options.discard("-")
            options.discard("7")
            options.discard("J")

        if board[x][left] == "|":
            options.discard("-")
            options.discard("7")
            options.discard("J")

        if board[x][left] == "F" or board[x][left] == "L":
            options.discard("F")
            options.discard("L")
            options.discard("|")

        if board[x][left] == "J" or board[x][left] == "7":
            options.discard("J")
            options.discard("7")
            options.discard("-")
    if right < y_limit:
        if board[x][right] == "#":
            options.discard("-")
            options.discard("F")
            options.discard("L")

        if board[x][right] == "F" or board[x][right] == "L":
            options.discard("F")
            options.discard("L")
            options.discard("-")
        if board[x][right] == "7" or board[x][right] == "J":
            options.discard("7")
            options.discard("J")
            options.discard("|")

        if board[x][right] == "|":
            options.discard("-")
            options.discard("F")
            options.discard("L")
        if board[x][right] == "-":
            options.discard("|")
            options.discard("7")
            options.discard("J")
    return list(options)


test = """F-7
|#|
L-J""".split("\n")


def printing_cost(board):
    total = 0
    x_limit = len(board)
    y_limit = len(board[0])
    for x in range(x_limit):
        for y in range(y_limit):
            pattern = board[x][y]
            if pattern != "." and pattern != "#":
                base = dict[board[x][y]]
                x_p = x + 1
                y_p = y * 1000
                position_factor = x_p + y_p
                cost = position_factor * base
                total += cost
    return total


x_limit = len(board)
y_limit = len(board[0])
total = x_limit * y_limit
total = 0
for x in range(x_limit):
    for y in range(y_limit):
        if new_board[x][y] == ".":
            total += 1
traces = []
dict = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
nums = []
count = 0
x = 0
y = 0
while count < total * 10:
    for x in range(x_limit - 1, -1, -1):
        for y in range(y_limit - 1, -1, -1):
            pattern = new_board[x][y]
            if pattern == ".":
                options = find_trace_pattern(x, y, new_board)
                if len(options) == 0:
                    count += 1
                elif len(options) == 1:
                    count += 1
                    resulting_pattern = options[0]
                    new_board[x][y] = resulting_pattern
                    # print(x, y, resulting_pattern)
                    # [print(i) for i in new_board]
                    # print()
                else:
                    count += 1
            # print(count, total)
# print(traces)
cnt = Counter(traces)
# print(cnt)
total = 0
for key, count in cnt.items():
    mul = dict[key]
    num = mul * count
    total += num
# print(total)
# print(sum(nums))
print(printing_cost(new_board))
