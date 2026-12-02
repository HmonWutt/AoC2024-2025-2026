from collections import defaultdict


def get_distance(start, next_hop):
    positions = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    if start == next_hop:
        return 6
    start_pos = positions[start]
    next_pos = positions[next_hop]
    if next_pos < start_pos:
        return 6 - start_pos + next_pos
    return next_pos - start_pos


def get_furthest_waypoint():
    pattern = "roygbv"  # should be parameter to function
    furthest = defaultdict(list)
    for from_index in range(6):
        waypoint = pattern[from_index]
        ind = from_index + 5
        count = 0
        for _ in range(6):
            furthest[waypoint].append(pattern[ind % 6])
            count += 1
            ind -= 1
    return furthest


def read_file(file_path):
    with open(file_path, "r") as f:
        waypoints = f.read().replace("\n", "")
    return waypoints


def do_part_one(start):
    total_length = 0
    for next_hop in waypoints:  # should be a function
        distance = get_distance(start, next_hop)  # does start exist?
        total_length += distance
        start = next_hop
    return total_length


def count_waypoints_frequency(start):
    counts = defaultdict(int)
    counts[start] = 1
    for waypoint in waypoints:
        if waypoint not in counts:
            counts[waypoint] = 0  # again...defaultdict and in a function
        counts[waypoint] += 1
    return counts


file_path = "input_day_2.txt"
waypoints = read_file(file_path)
furthest = get_furthest_waypoint()
# print(furthest)
total_length = do_part_one("r")
print("part 1: ", total_length)
jumps = 0
start = "r"
seen = set()
counts = count_waypoints_frequency("r")
while len(seen) < len(counts.keys()):
    seen.add(start)
    for farthest in furthest[start]:
        if farthest in counts:  # isn't this always the case?no
            seen.add(farthest)
            distance = get_distance(start, farthest)
            jumps += distance
            start = farthest
            break


for _, count in counts.items():
    jumps += (count - 1) * 6
print("Part 2: ", jumps)
