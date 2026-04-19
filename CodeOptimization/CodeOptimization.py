# CODE OPTIMIZATION: BASIC BLOCKS + CFG

def split(line):
    return line.split()


def find_basic_blocks(program):
    leaders = set()
    n = len(program)

    leaders.add(0)

    for i in range(n):
        tokens = split(program[i])

        if "goto" in tokens:
            target = int(tokens[-1]) - 1
            leaders.add(target)

            if i + 1 < n:
                leaders.add(i + 1)

    leader_list = sorted(leaders)
    blocks = []

    for i in range(len(leader_list)):
        start = leader_list[i]
        end = leader_list[i + 1] if i + 1 < len(leader_list) else n
        blocks.append(program[start:end])

    return blocks, leader_list


def build_cfg(blocks, leaders):
    cfg = {}

    for i in range(len(blocks)):
        name = f"B{i+1}"
        cfg[name] = []

        last = blocks[i][-1]
        tokens = split(last)

        has_goto = "goto" in tokens
        is_cond = "if" in tokens

        if has_goto:
            target = int(tokens[-1]) - 1

            if target in leaders:
                target_block = leaders.index(target)
                cfg[name].append(f"B{target_block+1}")

            if is_cond and i + 1 < len(blocks):
                cfg[name].append(f"B{i+2}")

        else:
            if i + 1 < len(blocks):
                cfg[name].append(f"B{i+2}")

    return cfg


# MAIN
n = int(input("Enter number of statements: "))
program = []

print("Enter statements:")
for _ in range(n):
    program.append(input())

blocks, leaders = find_basic_blocks(program)

print("\n--- BASIC BLOCKS ---")
for i, block in enumerate(blocks):
    print(f"\nB{i+1}:")
    for stmt in block:
        print(stmt)

cfg = build_cfg(blocks, leaders)

print("\n--- CFG ---")
for b, edges in cfg.items():
    print(f"{b} -> {' '.join(edges)}")