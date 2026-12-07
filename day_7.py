import re
from collections import defaultdict


def read_file(file_path):
    with open(file_path, "r") as f:
        waypoints = f.read().split("\n")
    return waypoints[:-1]


def string_to_int(string):
    if string[0] == "-":
        return -(int(string[1:]))
    return int(string[1:])


def find_between(first_point, second_point, found_coordinates):
    if first_point in found_coordinates and second_point in found_coordinates:
        x1, y1 = found_coordinates[first_point]
        x2, y2 = found_coordinates[second]
        x = (x1 + x2) // 2
        y = (y1 + y2) // 2
        return [x, y]
    return [None, None]


def find_offset(offset_letter, x_offset, y_offset, found_coordinates):
    if offset_letter in found_coordinates:
        x, y = found_coordinates[offset_letter]
        offset_x = string_to_int(x_offset)
        offset_y = string_to_int(y_offset)
        x_new = offset_x + x
        y_new = offset_y + y
        return [x_new, y_new]
    return [None, None]


def find_coordinates(first, second, offset, found_coordinates):
    if offset:
        return find_offset(offset, first, second, found_coordinates)
    return find_between(first, second, found_coordinates)


lines = read_file("input_7.txt")
found_coordinates = defaultdict(list)
to_find_coordinates = defaultdict(list)
for line in lines:
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        name, x, y = m.groups()
        found_coordinates[name] = [int(x), int(y)]

    elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        name, dx, dy, ref = m.groups()
        to_find_coordinates[name] = [dx, dy, ref]

    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        name, a, b = m.groups()
        to_find_coordinates[name] = [a, b, None]

keys_to_remove = set()
while "SHOVEL" not in found_coordinates:
    for key in keys_to_remove:
        # print("removed: ", key)
        to_find_coordinates.pop(key)
    keys_to_remove = set()
    # print(len(to_find_coordinates))
    for key, value in to_find_coordinates.items():
        first, second, offset = value
        x, y = find_coordinates(first, second, offset, found_coordinates)
        if x:
            found_coordinates[key] = [x, y]
            keys_to_remove.add(key)

print(found_coordinates["SHOVEL"])
