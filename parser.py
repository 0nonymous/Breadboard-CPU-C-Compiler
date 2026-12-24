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


def parse_operand(tokens, x, mem_alloc):
    check_bounds(tokens, x)

    # Variable operand
    if is_identifier(tokens[x]):
        if tokens[x] not in mem_alloc:
            raise SyntaxError("undefined variable")
        return f"@{mem_alloc[tokens[x]]:04x}", x + 1

    # Constant operand
    value, x = parse_value(tokens, x)
    return f"${value:02x}", x


def parse_arithmetic(tokens, x, mem_alloc, assembly):
    # TODO: implement arithmetic.
    # x points to the first operator; return x pointing to the semicolon.
    # raise SyntaxError("arithmetic not implemented")

    # we lowkey have to find the next operator which is + or -
    operation = None
    check_bounds(tokens, x)
    if tokens[x] == "+":
        operation = "add"
    elif tokens[x] == "-":
        operation = "sub"
    else:
        raise SyntaxError("expected arithmetic operator")

    x += 1
    check_bounds(tokens, x)

    operand, x = parse_operand(tokens, x, mem_alloc)
    if operation == "add":
        assembly.append(f"  add {operand}")
    else:
        assembly.append(f"  sub {operand}")


    check_bounds(tokens, x)
    if tokens[x] != ";":
        x = parse_arithmetic(tokens, x, mem_alloc, assembly)

    return x


def parse_assignment(tokens, x, name, mem_alloc, assembly):
    x = expect_token(tokens, x, "=")

    # Load first operand
    operand, x = parse_operand(tokens, x, mem_alloc)
    assembly.append(f"  lda {operand}")

    # Optional arithmetic
    check_bounds(tokens, x)
    if tokens[x] != ";":
        x = parse_arithmetic(tokens, x, mem_alloc, assembly)

    # Store final result
    assembly.append(f"  sta @{mem_alloc[name]:04x}")
    return x


def parser(tokens):
    mem_alloc = {}
    addr = 2048
    assembly = []
    data_types = ["uint8_t"]
    x = 0

    try:
        while x < len(tokens):
            # Variable declaration
            if tokens[x] in data_types:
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
                    x = parse_assignment(tokens, x, name, mem_alloc, assembly)

                # Statement termination
                x = expect_token(tokens, x, ";")

            # Variable assignment
            elif is_identifier(tokens[x]):
                name = tokens[x]
                if name not in mem_alloc:
                    raise SyntaxError("undefined variable")
                x += 1
                x = parse_assignment(tokens, x, name, mem_alloc, assembly)
                x = expect_token(tokens, x, ";")
            else:
                raise SyntaxError("unacceptable token")

    except SyntaxError as error:
        print(error)
        if x < len(tokens):
            print(f"Unexpected token: '{tokens[x]}'")
        else:
            print("Unexpected end of file")
        return -1

    return mem_alloc, assembly
