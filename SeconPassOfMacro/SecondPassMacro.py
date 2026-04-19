# PASS 2 OF MACRO PROCESSOR

MNT = [("RDBUFF", 0)]

PLA = ["&LINDEX", "&BUFADR", "&BUFLTH"]

MDT = [
    "RDBUFF &LINDEX &BUFADR &BUFLTH",
    "CLEAR X",
    "CLEAR A",
    "LDT #4096",
    "MEND"
]


def expand_macro(macro_name, actual_args):

    index = -1

    # Find macro
    for name, idx in MNT:
        if name == macro_name:
            index = idx
            break

    if index == -1:
        print("Macro not found!")
        return

    print("\n--- Expanded Code ---")

    for i in range(index + 1, len(MDT)):

        if MDT[i] == "MEND":
            break

        line = MDT[i]

        # Replace parameters
        for j in range(len(PLA)):
            line = line.replace(PLA[j], actual_args[j])

        print(line)


# Macro call
args = ["F1", "BUFFER", "LENGTH"]

expand_macro("RDBUFF", args)