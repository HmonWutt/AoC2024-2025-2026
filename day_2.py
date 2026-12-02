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
    pattern = "roygbv"
    furthest = {}
    for from_index in range(6):
        waypoint = pattern[from_index]
        furthest[waypoint] = []
        ind = from_index + 5
        count = 0
        while count < 5:
            furthest[waypoint].append(pattern[ind % 6])
            count += 1
            ind -= 1
    return furthest


with open("input_day_2.txt", "r") as f:
    waypoints = f.read().replace("\n", "")
    furthest = get_furthest_waypoint()
    # print(furthest)
    start = "r"
    total_length = 0
    for next_hop in waypoints:
        distance = get_distance(start, next_hop)
        total_length += distance
        start = next_hop
    print("part 1: ", total_length)
    counts = {}
    jumps = 0
    start = "r"
    counts[start] = 1
    for waypoint in waypoints:
        if waypoint not in counts:
            counts[waypoint] = 0
        counts[waypoint] += 1
    seen = set()
    start = "r"
    while len(seen) < len(counts.keys()):
        seen.add(start)
        for farthest in furthest[start]:
            if farthest in counts:
                seen.add(farthest)
                distance = get_distance(start, farthest)
                jumps += distance
                start = farthest
                break


for _, count in counts.items():
    jumps += (count - 1) * 6
print("Part 2: ", jumps)
