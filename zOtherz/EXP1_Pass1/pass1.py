# PASS 1 OF TWO PASS ASSEMBLER

MOT = {
    "MOVER": ("IS", 1),
    "MOVEM": ("IS", 2),
    "ADD": ("IS", 3),
    "SUB": ("IS", 4),
    "MULT": ("IS", 5),
    "DIV": ("IS", 6)
}

POT = {
    "START": ("AD", 1),
    "END": ("AD", 2),
    "DS": ("DL", 1),
    "DC": ("DL", 2)
}

REG = {
    "AREG": 1,
    "BREG": 2,
    "CREG": 3,
    "DREG": 4
}

symbol_table = {}
literal_table = []
intermediate_code = []

LC = 0

print("Enter Assembly Program (Type END to stop):")

program = []
while True:
    line = input().strip()
    program.append(line)
    if "END" in line:
        break

for line in program:
    if line == "":
        continue

    parts = line.replace(",", "").split()

    # START
    if parts[0] == "START":
        LC = int(parts[1])
        intermediate_code.append(f"(AD,01) (C,{LC})")
        continue

    # LABEL handling
    if parts[0] not in MOT and parts[0] not in POT:
        label = parts[0]
        symbol_table[label] = LC
        parts = parts[1:]

    opcode = parts[0]

    # MACHINE INSTRUCTION
    if opcode in MOT:
        code = MOT[opcode][1]
        reg = ""
        operand = ""

        # Register
        if len(parts) > 1 and parts[1] in REG:
            reg = f"(R,{REG[parts[1]]})"

        # Operand
        if len(parts) > 2:
            op = parts[2]

            # Literal
            if op.startswith("="):
                if op not in literal_table:
                    literal_table.append(op)
                index = literal_table.index(op) + 1
                operand = f"(L,{index})"

            # Symbol
            else:
                if op not in symbol_table:
                    symbol_table[op] = "-"
                index = list(symbol_table.keys()).index(op) + 1
                operand = f"(S,{index})"

        intermediate_code.append(f"{LC} (IS,{code:02}) {reg} {operand}")
        LC += 1

    # DS
    elif opcode == "DS":
        size = int(parts[1])
        intermediate_code.append(f"{LC} (DL,01) (C,{size})")
        LC += size

    # DC
    elif opcode == "DC":
        value = parts[1]
        intermediate_code.append(f"{LC} (DL,02) (C,{value})")
        LC += 1

    # END
    elif opcode == "END":
        intermediate_code.append("(AD,02)")
        break


# OUTPUT
print("\n===== INTERMEDIATE CODE =====")
for ic in intermediate_code:
    print(ic)

print("\n===== SYMBOL TABLE (ST) =====")
print("Index\tSymbol\tAddress")
for i, (sym, addr) in enumerate(symbol_table.items(), 1):
    print(i, "\t", sym, "\t", addr)

print("\n===== LITERAL TABLE (LT) =====")
print("Index\tLiteral")
for i, lit in enumerate(literal_table, 1):
    print(i, "\t", lit)

print("\n===== MACHINE OPCODE TABLE (MOT) =====")
print("Mnemonic\tType\tOpcode")
for key, value in MOT.items():
    print(key, "\t\t", value[0], "\t", value[1])

print("\n===== PSEUDO OPCODE TABLE (POT) =====")
print("Directive\tType\tCode")
for key, value in POT.items():
    print(key, "\t\t", value[0], "\t", value[1])