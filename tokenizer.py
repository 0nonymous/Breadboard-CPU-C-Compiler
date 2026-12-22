import re

def tokenizer(program):
    tokens = []
    with open(program, "r") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            print(line_number, line)

            tokens.extend(re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\d+|//.*|\S", line))

    x = 0
    while (x < len(tokens)):
        if tokens[x][:2] == "//":
            tokens.pop(x)
        else:
            x += 1

    return tokens