from calendar import c


with open("input_day_2.txt","r") as f:
    waypoints = f.read()
    pattern = "roygbv"
    positions = {
        "r":1,
        "o":2,
        "y":3,
        "g":4,
        "b":5,
        "v":6
    }
    furthest = {}
    for i,(position,num) in enumerate(positions.items()):
        furthest[position] = []
        ind = i-1
        count = 0
        while count < 5:
            furthest[position].append(pattern[((ind+6)%6)])
            count+=1
            ind-=1
    print(furthest)
    start = "r"
    total_length = 0
    for next_hop in waypoints:
        if next_hop == "\n":
            continue
        if start == next_hop:
            distance=6
        else:
            start_pos = (positions[start])
            next_pos= (positions[next_hop])
            if next_pos < start_pos:

                distance = 6 - start_pos + next_pos

            else:
                distance = next_pos - start_pos
        total_length+= distance
        start = next_hop
    #print(total_length)
    counts = {}
    jumps = 0
    distance = 0
    start = "r"
    current_index = 0
    counts[start]=1
    for waypoint in waypoints:
        if waypoint == '\n':
            continue
        if waypoint not in counts:
            counts[waypoint] = 0
        counts[waypoint]+=1
    seen = set()
    start = "r"
    while len(seen) < len(counts.keys()):
        seen.add(start)
        for farthest in furthest[start]:
            if farthest not in seen and farthest in counts:
                start_pos = (positions[start])
                next_pos= (positions[farthest])
                if next_pos < start_pos:

                    distance = 6 - start_pos + next_pos

                else:
                    distance = next_pos - start_pos
                seen.add(farthest)
                jumps+=distance

                print(start,", ",farthest)
                start = farthest
                break


print(counts)
for _,count in counts.items():
    jumps+= (count-1)*6
print(jumps)

        
