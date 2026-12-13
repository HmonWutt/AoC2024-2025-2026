seed = "grbnkwpq"
# seed = "abcde"

original_len = len(seed)
start_index = 1349
password_len = 16
end_index = start_index + password_len
total = 0
iterations_needed = 0
# start_index_2 = 100000000000000 + start_index
start_index_2 = start_index
end_index = start_index_2 + password_len
while total < end_index:
    iterations_needed += 1
    total += iterations_needed
print(iterations_needed)
for i in range(1, iterations_needed):
    # reverse = seed[i : i + 1]
    reverse = seed[:i][::-1]
    seed = seed[1:] + reverse
    # print("step", i)
    # print(reverse)
    # print(seed)
print("len of seed", len(seed))
print(seed[len(seed) - iterations_needed :])
# print("dceacbed" in seed)
# print(seed.find("dceacbed"))
# print(seed.find("krbknbpwkngqpwkr"))
# print("would be len", original_len + sum([i for i in range(60)]))
# print(start_index - len(seed))
# print(len(seed) - start_index)
# print("dceacbed" in seed)
# start = seed.find("dceacbed")
# start = 5
# print("start", start)
# print("end", start + password_len)
# print(len(seed))
# print(seed[start_index:])
# print(len(seed) - start + password_len)
# print(seed)
# print(seed[start : start + password_len])
# print("part one: ", seed[start_index : start_index + password_len])
# print("krbknbpwkngqpwkr" in seed)
# print(len(seed))
# print(seed[: password_len + 1])
#
# seed = "grbnkwpq"
# for i in range(0, iterations_needed):
#     reverse = seed[i : i + 1][::-1]
#     seed = seed + reverse[:2]
# print("part two: ", seed[start_index_2:end_index])
# print(len(seed))
