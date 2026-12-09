from collections import defaultdict, deque


def read_file(file_path):
    with open(file_path, "r") as f:
        connections = f.read().split("\n")
    return connections[:-1]


def connect_each_line(lines):
    connected = defaultdict(set)
    for line in lines:
        main, others = line.split("-")
        others = others.split(",")
        for each in others:
            connected[main].add(each)
            connected[each].add(main)
    return connected


def get_corners(connected_lines):
    corners = []
    for key, value in connected_lines.items():
        if len(value) == 2:
            corners.append(key)

    return corners


def bfs(graph, start, end):
    visited = {start}
    queue = deque([(0, start)])
    while queue:
        distance, u = queue.popleft()
        if u == end:
            return distance
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append((distance + 1, v))
    return distance


def find_middle_point(corners, connected_lines):
    for key, _ in connected_lines.items():
        distance = bfs(connected_lines, corners[0], key)
        count = 1
        for corner in corners[1:]:
            new_distance = bfs(connected_lines, corner, key)
            if new_distance != distance:
                break

            # print("old_distance ", distance)
            # print(" new ", new_distance)
            count += 1
        if count == 4:
            return key
    return None


def map_diamond(anchor, distance):
    x_origin, y_origin = anchor
    diamond = set()
    # print(anchor, distance)
    for x in range(distance + 1):
        for y in range(distance, -1, -1):
            if x + y == distance:
                x_new_1 = x_origin + x
                y_new_1 = y_origin + y
                diamond.add((x_new_1, y_new_1))
                x_new = x_origin - x
                y_new = y_origin - y
                diamond.add((x_new, y_new))
                diamond.add((x_new_1, y_new))
                diamond.add((x_new, y_new_1))
    # print("points: ", len(diamond))
    return diamond


input = read_file("input.txt")

connected_lines = connect_each_line(input)
corners = get_corners(connected_lines)
# middle_point = find_middle_point(corners, connected_lines)
# print("part one: ", middle_point)


# point_1 = (11, 20)
# point_2 = (10, 22)
# point_3 = (12, 20)
point_1 = (47, 30)
point_2 = (29, 59)
point_3 = (56, 35)


def find_coordinate_of_a_point(point_ID, *points):
    coordinate = set()
    diamonds = set()
    for id, point in enumerate(points):
        if id == 3:
            id = 779
        distance_1 = bfs(connected_lines, str(id + 1), point_ID)
        diamond = map_diamond(point, distance_1)
        diamonds = diamond | diamonds
        if id == 0:
            coordinate = coordinate | diamond
        else:
            coordinate = coordinate.intersection(diamond)
    draw_diamonds(coordinate, diamonds)
    return coordinate


def draw_diamonds(in_the_grid, diamonds):
    print(in_the_grid)
    CBOLD = "\33[1m"
    CRED = "\033[91m"
    CEND = "\033[0m"
    CGREEN = "\33[32m"
    CYELLOW = "\33[33m"
    for i in range(-20, 100):
        str = ""
        for j in range(-25, 100):
            if (i, j) == (47, 30):
                str = str + CRED + "1" + CEND
            elif (i, j) == (29, 59):
                str = str + CRED + "2" + CEND
            elif (i, j) == (56, 35):
                str = str + CRED + "3" + CEND
            elif (i, j) in in_the_grid:
                str = str + CBOLD + CYELLOW + "*" + CEND
            elif (i, j) in diamonds:
                str = str + "`"
            else:
                str = str + "."
        print(str)


point_4 = None
point_4_coordinate = None
for each in connected_lines:
    grid = find_coordinate_of_a_point(each, point_1, point_2, point_3)
    if len(grid) < 2:
        point_4 = each
        print("fourth point: ", grid, point_4)
        for coordinate in grid:
            point_4_coordinate = coordinate
        break

print(find_coordinate_of_a_point("2026", point_1, point_2, point_3, point_4_coordinate))
