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


# maze = """#########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################""".split("\n")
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
