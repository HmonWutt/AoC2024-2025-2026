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
    for x in range(distance + 1):
        for y in range(distance, -1, -1):
            if x + y == distance:
                # print(x, y, distance, y_origin)
                x_new = x_origin + x
                y_new = y_origin + y
                diamond.add((x_new, y_new))
                x_new = x_origin - x
                y_new = y_origin - y
                diamond.add((x_new, y_new))

            # print(x_origin, ",", y_origin)
            # print("distance: ", distance)
            # print(x_new, ",", y_new)
    print("within distance", diamond)
    return diamond


input = read_file("input.txt")
connected_lines = connect_each_line(input)
corners = get_corners(connected_lines)
middle_point = find_middle_point(corners, connected_lines)
print("part one: ", middle_point)

# distance_1 = bfs(connected_lines, "1", "7")
# distance_2 = bfs(connected_lines, "2", "7")
# distance_3 = bfs(connected_lines, "3", "7")
#
# diamond = map_diamond((11, 20), distance_1)
# diamond_2 = map_diamond((10, 22), distance_2)
# diamond_3 = map_diamond((12, 20), distance_3)
#
distance_1 = bfs(connected_lines, "1", "2026")
distance_2 = bfs(connected_lines, "2", "2026")
distance_3 = bfs(connected_lines, "3", "2026")

diamond = map_diamond((47, 30), distance_1)
diamond_2 = map_diamond((29, 59), distance_2)
diamond_3 = map_diamond((56, 35), distance_3)
intersect = diamond.intersection(diamond_2)
print("interscet", intersect)
in_the_grid = intersect.intersection(diamond_3)
print("in the grid", in_the_grid)
