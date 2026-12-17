import dis
from collections import defaultdict, deque
from heapq import heapify, heappop, heappush


def read_file(file_path):
    with open(file_path, "r") as f:
        lines = f.read().split("\n\n")
    return lines[:-1]


def find_shelter(maze, start_x, start_y, steps, dirs, visited):
    dict = {(-1, 0): "U", (1, 0): "D", (0, -1): "L", (0, 1): "R"}
    if maze[start_x][start_y] == "S":
        return steps
    visited.add((start_x, start_y))
    if not dirs:
        dirs = []
    for i in ((1, 0), (-1, 0), (0, -1), (0, 1)):
        x, y = i
        next_x = start_x + x
        next_y = start_y + y
        dir = dict[(x, y)]
        if (next_x, next_y) in visited:
            continue
        if next_x == start_x and next_y == start_y:
            continue
        if maze[next_x][next_y] == "#":
            continue
        # print(dir, next_x, next_y, steps)
        visited.add((next_x, next_y))
        dirs.append(i)
        return find_shelter(maze, next_x, next_y, steps + dir, dirs, visited)
    x, y = dirs.pop()
    dir = dict[(-x, -y)]
    # print("go back", dir)
    visited.add((start_x - x, start_y - y))
    return find_shelter(maze, start_x - x, start_y - y, steps[:-1], dirs, visited)


def find_start(maze):
    starts = []
    for y in range(len(maze[0])):
        if maze[1][y] == "@":
            starts.append((1, y))
    return starts


mazes = read_file("input.txt")
answer = 1
for maze in mazes:
    total = 0
    maze = maze.split("\n")
    starts = find_start(maze)
    for start in starts:
        x, y = start
        dirs = []
        steps = find_shelter(maze, x, y, "", [], set())
        print(steps)
        total += len(steps)
    print(total)
    answer *= total
print("part 1:", answer)


def get_position_of_shelters_and_robots(maze):
    x_limit = len(maze)
    y_limit = len(maze[0])
    robots = []
    shelters = []
    for x in range(x_limit):
        for y in range(y_limit):
            if maze[x][y] == "@":
                robots.append((x, y))

            elif maze[x][y] == "S":
                shelters.append((x, y))
    return shelters, robots


def get_distance_of_every_tile_from_shelter(end, start, maze):
    x_limit = len(maze)
    y_limit = len(maze[0])
    dict = defaultdict(int)
    q = deque([(end, 0)])
    visited = set()
    while q:
        current, distance = q.pop()

        dict[current] = distance
        if current == start:
            return dict
        visited.add(current)
        for neighbour in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            xn, yn = neighbour
            x, y = current
            x_next = xn + x
            y_next = yn + y
            if (
                (x_next, y_next) not in visited
                and 0 <= x_next < x_limit
                and 0 <= y_next < y_limit
                and maze[x_next][y_next] != "#"
            ):
                q.append(((x + xn, y + yn), distance + 1))
    return dict


maze = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################""".split("\n")

shelters, robots = get_position_of_shelters_and_robots(maze)
print(shelters, robots)
x_limit = len(maze)
y_limit = len(maze[0])
distance_dict = {}
for i in range(len(robots)):
    shelter = shelters[i]
    robot = robots[i]
    distance = get_distance_of_every_tile_from_shelter(shelter, robot, maze)
    distance_dict = distance_dict | distance
    print(distance_dict)


def get_heuristic(current, goal):
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])


def all_in_shelter(robots, maze):
    all = True
    for x, y in robots:
        if maze[x][y] != "S":
            return False

    return all


def move_all(robots, next, maze):
    x_limit = len(maze)
    y_limit = len(maze[0])
    new_coordinates = []
    x, y = next
    for xr, yr in robots:
        xn = xr + x
        yn = yr + y
        if maze[xn][yn] == "#" or xn < 0 or xn >= x_limit or yn < 0 or yn >= y_limit:
            new_coordinates.append((xr, yr))
        else:
            new_coordinates.append((xn, yn))
    # print("try moving", new_coordinates)
    return tuple(new_coordinates)


def find_shelter_for_all_robots(robots, shelters, maze, distance_dict, count):

    distances = []
    for i, each in enumerate(robots):
        goal = shelters[i]
        heuristic = get_heuristic(each, goal)
        distances.append(heuristic)
    distance = max(distances)

    to_explore = [(distance, (0, 0), distance, count)]
    heapify(to_explore)
    seen = set()
    while to_explore:
        current = heappop(to_explore)
        distance, next, distance, count = current
        print("Robots are here", robots)
        seen.add(tuple(robots))
        robots = move_all(robots, next, maze)
        if all_in_shelter(robots, maze):
            return count

        potential_next = []

        for offset in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            heuristics = []
            next = []
            for ind, robot in enumerate(robots):
                xn, yn = offset
                x, y = robot
                x_next = xn + x
                y_next = yn + y
                goal = shelters[ind]
                if maze[x_next][y_next] == "#":
                    continue
                d = distance_dict[(x_next, y_next)]
                heuristic = get_heuristic(robot, goal)
                # print("goal", goal)
                # print("heuristic ", heuristic)
                heuristics.append(heuristic + count)
                # print("new total distance", total_distance)
            if not heuristics:
                continue
            max_h = max(heuristics)
            potential_next.append((max_h, offset))
        potential_next.sort(key=lambda x: x[0])
        distance, (x, y) = potential_next[0]
        heappush(to_explore, (distance, (x, y), distance, count))
    print(robots)
    return count


distance = find_shelter_for_all_robots(robots, shelters, maze, distance_dict, 0)
print(distance)
