pattern_to_base = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n")
    return lines[:-1]


def find_trace_pattern(x, y, board):
    x_limit = len(board)
    y_limit = len(board[0])
    options = {"F", "L", "7", "|", "J", "-"}
    if y == 0:
        options = options - {"7", "J", "-"}
    if y == y_limit - 1:
        options = options - {"F", "L", "-"}
    if x == 0:
        options = options - {"L", "J", "|"}
    if x == x_limit - 1:
        options = options - {"F", "7", "|"}
    up = x - 1
    down = x + 1
    left = y - 1
    right = y + 1
    if up >= 0:
        target = board[up][y]
        if target in ["7", "F", "|"]:
            options = options - {"7", "F", "-"}
        if target in ["L", "J", "#", "-"]:
            options = options - {"L", "J", "|"}
    if down < x_limit:
        target = board[down][y]
        if target in ["#", "-", "7", "F"]:
            options = options - {"F", "|", "7"}
        if target in ["L", "J", "|"]:
            options = options - {"L", "J", "-"}
    if left >= 0:
        target = board[x][left]
        if target in ["#", "|", "J", "7"]:
            options = options - {"-", "7", "J"}
        if target in ["F", "L", "-"]:
            options = options - {"F", "L", "|"}

    if right < y_limit:
        target = board[x][right]
        if target in ["#", "L", "F", "|"]:
            options = options - {"-", "F", "L"}

        if target in ["7", "J", "-"]:
            options = options - {"7", "J", "|"}

    return list(options)


def printing_cost(board):
    total = 0
    x_limit = len(board)
    y_limit = len(board[0])
    for x in range(x_limit):
        for y in range(y_limit):
            pattern = board[x][y]
            if pattern != "." and pattern != "#":
                base = pattern_to_base[board[x][y]]
                position_factor = x + 1 + y * 1000
                cost = position_factor * base
                total += cost
    return total


board = read_file("input.txt")
new_board = []
for row in board:
    new_row = []
    for col in row:
        new_row.append(col)
    new_board.append(new_row)

x_limit = len(board)
y_limit = len(board[0])
total = x_limit * y_limit
count = 0
while count < total * 3:
    for x in range(x_limit):
        for y in range(y_limit):
            pattern = new_board[x][y]
            if pattern == ".":
                count += 1
                options = find_trace_pattern(x, y, new_board)
                if len(options) == 1:
                    resulting_pattern = options[0]
                    new_board[x][y] = resulting_pattern

print(printing_cost(new_board))
