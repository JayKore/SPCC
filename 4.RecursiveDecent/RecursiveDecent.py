# RECURSIVE DESCENT PARSER

productions = []
n = int(input("Enter number of productions: "))

print("Enter productions (Example S->aA):")
for _ in range(n):
    prod = input().strip()
    lhs, rhs = prod.split("->")
    productions.append((lhs, rhs))

start = input("Enter start symbol: ").strip()
input_str = input("Enter input string: ").strip()

indent = 0


def print_indent():
    print("  " * indent, end="")


def derive(symbol, pos):

    global indent

    # Terminal
    if not symbol.isupper():
        if pos[0] < len(input_str) and input_str[pos[0]] == symbol:
            print_indent()
            print(f"Match terminal {symbol}")
            pos[0] += 1
            return True
        return False

    # Non-terminal
    for lhs, rhs in productions:
        if lhs == symbol:

            temp_pos = pos[0]

            print_indent()
            print(f"{symbol} -> {rhs}")

            indent += 1

            success = True

            for ch in rhs:
                if not derive(ch, [temp_pos]):
                    success = False
                    break
                temp_pos += 1

            indent -= 1

            if success:
                pos[0] = temp_pos
                return True

    return False


print("\n===== PARSING STEPS =====\n")

pos = [0]

if derive(start, pos) and pos[0] == len(input_str):
    print("\nString Accepted")
else:
    print("\nString Rejected")