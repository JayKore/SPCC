# PASS 2 OF TWO PASS ASSEMBLER (PYTHON)

MOT = {
    "MOVER": ("04", 3),
    "ADD": ("01", 3),
    "SUB": ("02", 3)
}

REG = {
    "AREG": "01",
    "BREG": "02",
    "CREG": "03"
}

# Tables
symbol_table = {}
literal_table = {}
intermediate_code = []

start_address = 0


def parse_line(line):
    return line.replace(",", "").split()


def pass1(program):
    global start_address

    LC = 0

    for line in program:
        parts = parse_line(line)
        if not parts:
            continue

        mnemonic = parts[0]

        # START
        if mnemonic == "START":
            start_address = int(parts[1])
            LC = start_address

        # END
        elif mnemonic == "END":
            intermediate_code.append(("END", "", ""))
            break

        else:
            label = ""
            operands = []

            # Label detection
            if mnemonic not in MOT:
                label = mnemonic
                mnemonic = parts[1]
                operands = parts[2:]
            else:
                operands = parts[1:]

            if label:
                symbol_table[label] = LC

            reg = operands[0] if len(operands) > 0 else ""
            operand = operands[1] if len(operands) > 1 else ""

            # Literal detection
            if operand.startswith("="):
                if operand not in literal_table:
                    literal_table[operand] = -1

            intermediate_code.append((mnemonic, reg, operand))
            LC += 1

    # Assign addresses to literals
    lit_addr = LC
    for lit in literal_table:
        literal_table[lit] = lit_addr
        lit_addr += 1


def pass2():
    machine_code = []
    LC = start_address

    for instr in intermediate_code:
        mnemonic, reg, operand = instr

        if mnemonic in MOT:
            opcode = MOT[mnemonic][0]
            reg_code = REG.get(reg, "00")

            addr = 0

            if operand in symbol_table:
                addr = symbol_table[operand]
            elif operand in literal_table:
                addr = literal_table[operand]

            machine_code.append(f"{LC}: {opcode} {reg_code} {addr}")
            LC += 1

    return machine_code


# MAIN
print("Enter assembly program (type END to stop):")

program = []
while True:
    line = input().strip()
    program.append(line)
    if line.startswith("END"):
        break

pass1(program)
machine_code = pass2()

# OUTPUT
print("\n===== PASS 1 OUTPUT =====")

print("\nSymbol Table:")
for sym, addr in symbol_table.items():
    print(sym, "->", addr)

print("\nLiteral Table:")
for lit, addr in literal_table.items():
    print(lit, "->", addr)

print("\nIntermediate Code:")
for ic in intermediate_code:
    print(ic)

print("\n===== PASS 2 OUTPUT =====")
for line in machine_code:
    print(line)