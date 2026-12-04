from operator import is_, ne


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
            if (top_row, right_col) not in input:
                continue
            bottom_row = top_row + square_size
            if (bottom_row, right_col) not in input:
                continue
            if (bottom_row, left_col) not in input:
                continue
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

from collections import Counter
from itertools import permutations


def is_duplicate(squares, square):
    for each in squares:
        for i in permutations(each):
            if square == list(i):
                return True
    return False


def repeat_point(square):
    for value in Counter(square).values():
        if value > 1:
            return True
    return False


def find_rotated_squares(input):
    squares = []
    for i, (top_row, left_col) in enumerate(input):
        for row, right_col in input[i + 1 :]:
            row_diff = row - top_row
            col_diff = right_col - left_col
            next_row = row + col_diff
            next_col = right_col - row_diff
            if (next_row, next_col) not in input:
                continue
            last_row = next_row - row_diff
            last_col = next_col - col_diff

            if (last_row, last_col) not in input:
                continue
            square = [
                (top_row, left_col),
                (row, right_col),
                (next_row, next_col),
                (last_row, last_col),
            ]
            # if repeat_point(square):
            #     continue
            if is_duplicate(squares, square):
                continue
            squares.append(square)

    # print(squares)
    return squares


squares_2 = find_rotated_squares(input)
print(len(squares_2))
