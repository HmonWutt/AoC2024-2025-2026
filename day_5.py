import math
import re
from itertools import product


def main(raw_input):
    input = extract_instruction(raw_input)
    numbers = set()
    for i in range(1, len(input) + 1):
        com = product(input, repeat=i)
        for each in com:
            if len(each) > 3:
                continue
            # print(each)
            result = button_to_display(each)
            # print(result)
            if result:
                numbers.add(int(result))
    print(numbers)
    print(sum(list(numbers)))


def extract_instruction(raw):
    pattern = r"(?:\[)(.*?)(?:\]\s?)"
    return re.findall(pattern, raw)


def button_to_display(instructions):
    total = ""
    for press in instructions:
        if len(press) == 1:
            total = total + press
        elif total and press == "oct":
            total = decimal_to_octal(math.floor(float(total)), "")

        elif total and press[0] == "*":
            num = int(press[1:])
            total_num = float(total)
            total = math.floor(total_num * num)
        elif total and press[0] == "/":
            num = int(press[1:])
            total_num = float(total)
            total = math.floor(total_num / num)
        elif press[1] == "-":
            if not total:
                total = "0"
            new = ""
            old = total
            for each in total:
                if each == press[0]:
                    new = new + press[-1]
                else:
                    new = new + each
            total = new

            # print(old, "...................", new)
        else:
            if len(total) <= 1:
                total = ""
            else:
                total = total[:-1]
        total = str(total)
    if not total:
        return 0
    return math.floor(float(total))


def octal_to_decimal(octal):
    decimal = 0
    for power, each in enumerate(octal[::-1]):
        num = int(each) * 8**power
        decimal += num
    return decimal


def decimal_to_octal(decimal, octal):
    if decimal == 0:
        return octal
    remainder = decimal % 8
    decimal = decimal // 8
    return decimal_to_octal(decimal, str(remainder) + octal)


def divide_octal_by_two(octal_str):
    total = 0
    for power, each in enumerate(octal_str[::-1]):
        num = int(each) * 2 * 8**power
        num = num / 2
        total += num
    return total


# input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
input = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"
main(input)
