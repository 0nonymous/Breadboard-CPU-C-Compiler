import re


def is_identifier(token):
    return re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token) is not None


def is_number(token):
    return re.fullmatch(r"\d+", token) is not None


def check_bounds(tokens, x):
    if x >= len(tokens):
        raise SyntaxError("incomplete statement")


def expect_token(tokens, x, expected):
    check_bounds(tokens, x)

    if tokens[x] != expected:
        raise SyntaxError(f"expected '{expected}'")

    return x + 1


def parse_value(tokens, x):
    value = 1

    check_bounds(tokens, x)

    if tokens[x] == "-":
        value = -1
        x += 1
        check_bounds(tokens, x)

    if not is_number(tokens[x]):
        raise SyntaxError("incompatible data type for uint8_t")

    value *= int(tokens[x])
    value %= 256

    return value, x + 1


def parser(tokens):
    mem_alloc = {}
    addr = 2048
    assembly = []

    data_types = ["uint8_t"]

    x = 0

    try:
        while x < len(tokens):

            # Variable declaration
            if tokens[x] not in data_types:
                raise SyntaxError("unacceptable token")

            x += 1
            check_bounds(tokens, x)

            # Variable identifier
            name = tokens[x]

            if not is_identifier(name):
                raise SyntaxError("unacceptable variable identifier")

            if name in mem_alloc:
                raise SyntaxError("variable already declared")

            # Memory allocation
            mem_alloc[name] = addr
            addr += 1

            x += 1
            check_bounds(tokens, x)

            # Optional initialization
            if tokens[x] == "=":
                x += 1
                value, x = parse_value(tokens, x)

                assembly.append(f"  lda ${value:02x}")
                assembly.append(f"  sta @{mem_alloc[name]:04x}")

            # Statement termination
            x = expect_token(tokens, x, ";")

    except SyntaxError as error:
        print(error)

        if x < len(tokens):
            print(f"Unexpected token: '{tokens[x]}'")
        else:
            print("Unexpected end of file")

        return -1
    return mem_alloc, assembly