import re

def parser(tokens):
  mem_alloc = {}
  addr = 2048
  assembly = []

  data_types = ["uint8_t"]

  x = 0
  while (x < len(tokens)):
    name = 0
    value = 1
    print(tokens[x])

    if data_types[0] == tokens[x]:
      print("variable declaration found")
      x += 1
      if x == len(tokens):
        print("incomplete statement")
        return -1

      if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", tokens[x]):
        print("variable identifier found")
        if tokens[x] in mem_alloc:
          print("variable of the same name already declared")
          return -1
        else:
          mem_alloc[tokens[x]] = addr
          addr += 1

          name = tokens[x]

          x += 1
          if x == len(tokens):
            print("incomplete statement")
            return -1

          if tokens[x] == "=":
            print("variable initialization")

            x += 1
            if x == len(tokens):
              print("incomplete statement")
              return -1

            if tokens[x] == "-":
              print("negative number")
              value = -1

              x += 1
              if x == len(tokens):
                print("incomplete statement")
                return -1

            if re.fullmatch(r"\d+", tokens[x]):
              value *= int(tokens[x])
              value %= 256
              assembly.append(f"  lda ${value:02x}")
              assembly.append(f"  sta @{mem_alloc[name]:04x}")
              x += 1
              if x == len(tokens):
                print("incomplete statement")
                return -1

              if tokens[x] == ";":
                print("line complete")
                x += 1
              else:
                print("missing ;")
                return -1

            else:
              print("incompatible data type for type uint8_")

          elif tokens[x] == ";":
            print("line complete")
            x += 1
          else:
            print("missing ;")
            return -1

      else:
        print("unacceptable variable identifier found")
        return -1

    else:
      print("unacceptable token")
      return -1


  return mem_alloc, assembly