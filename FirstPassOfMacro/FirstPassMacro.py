 # PASS 1 OF MACRO PROCESSOR

MNT = []   # Macro Name Table
MDT = []   # Macro Definition Table
PLA = []   # Parameter List Array

mdtc = 0
mntc = 0


def add_to_mnt(name, index):
    MNT.append((name, index))


def add_to_mdt(line):
    MDT.append(line)


def add_to_pla(param):
    PLA.append(param)


print("Enter Macro Program (type END to stop):")

program = []
while True:
    line = input().strip()
    program.append(line)
    if line == "END":
        break

in_macro = False
macro_name = ""

for line in program:

    parts = line.replace(",", "").split()

    if not parts:
        continue

    # Detect MACRO start
    if parts[0] == "MACRO":
        in_macro = True
        continue

    if in_macro:

        # End of macro
        if parts[0] == "MEND":
            add_to_mdt("MEND")
            in_macro = False
            PLA.clear()
            continue

        # Macro header
        if mntc == len(MNT):

            macro_name = parts[0]
            add_to_mnt(macro_name, len(MDT))

            # Extract parameters
            for param in parts[1:]:
                add_to_pla(param)

            add_to_mdt(line)

        else:
            add_to_mdt(line)

# OUTPUT

print("\n===== MACRO NAME TABLE (MNT) =====")
print("Index\tName\tMDT Index")
for i, (name, idx) in enumerate(MNT, 1):
    print(i, "\t", name, "\t", idx)

print("\n===== MACRO DEFINITION TABLE (MDT) =====")
for i, line in enumerate(MDT, 1):
    print(i, "\t", line)

print("\n===== PARAMETER LIST ARRAY (PLA) =====")
for i, param in enumerate(PLA, 1):
    print(i, "\t", param)