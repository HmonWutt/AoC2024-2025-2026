from collections import defaultdict, deque
from enum import unique
from this import d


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


input = read_file("input.txt")

connected_lines = connect_each_line(input)
corners = []
for key, value in connected_lines.items():
    if len(value) == 2:
        corners.append(key)

print(corners)


def bfs(graph, start, end):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        u = queue.popleft()

        order.append(u)
        if u == end:
            return order
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
    return order


def find_middle_point(corners, connected_lines):
    for key, _ in connected_lines.items():
        distance = len(bfs(connected_lines, corners[0], key))
        count = 1
        # print("old_distance ", distance)
        for corner in corners[1:]:
            new_distance = len(bfs(connected_lines, corner, key))
            if abs(new_distance - distance) > 4:
                break

            print(" new ", new_distance)
            count += 1
        if count == 4:
            print("old: ", distance)
            return key
    return None


middle_point = 1024
print("middle point: ", find_middle_point(corners, connected_lines))
