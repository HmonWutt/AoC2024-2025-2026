def read_file(file_path):
    with open(file_path, "r") as f:
        waypoints = f.read().split("\n")
    return waypoints[:-1]


def get_hash_coordinates(input):
    limit = len(input)
    output = []
    for row in range(limit):
        for col in range(limit):
            if input[row][col] == "#":
                output.append((row, col))
    return output


def find_squares(input):
    squares = set()
    square_size = 0
    for i, (top_row, left_col) in enumerate(input):
        for row, right_col in input[i + 1 :]:
            if top_row != row:
                continue

            square_size = right_col - left_col
            if (top_row, right_col) in input:
                bottom_row = top_row + square_size
                if (bottom_row, right_col) in input:
                    if (bottom_row, left_col) in input:
                        square = (
                            top_row,
                            left_col,
                            top_row,
                            right_col,
                            bottom_row,
                            right_col,
                            bottom_row,
                            left_col,
                        )
                        if square not in squares:
                            squares.add(square)
    return squares


input = read_file("input_day_3.txt")
input = get_hash_coordinates(input)
squares = find_squares(input)
print(len(squares))
