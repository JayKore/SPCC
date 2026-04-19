# INTERMEDIATE CODE GENERATION (ICG)

def precedence(op):
    if op in ['+', '-']:
        return 1
    if op in ['*', '/']:
        return 2
    if op == '^':
        return 3
    return 0


def infix_to_postfix(infix):
    stack = []
    postfix = ""

    for ch in infix:
        if ch.isalnum():
            postfix += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            stack.pop()
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)

    while stack:
        postfix += stack.pop()

    return postfix


def generate_icg(postfix):
    stack = []
    temp_count = 1

    print("\n=== THREE ADDRESS CODE ===")

    quadruple = []
    triple = []

    for ch in postfix:
        if ch.isalnum():
            stack.append(ch)
        else:
            op2 = stack.pop()
            op1 = stack.pop()

            temp = f"T{temp_count}"
            temp_count += 1

            print(f"{temp} = {op1} {ch} {op2}")

            quadruple.append((ch, op1, op2, temp))
            triple.append((ch, op1, op2))

            stack.append(temp)

    print("\n=== QUADRUPLE ===")
    print("Op Arg1 Arg2 Result")
    for q in quadruple:
        print(q)

    print("\n=== TRIPLE ===")
    print("Index Op Arg1 Arg2")
    for i, t in enumerate(triple):
        print(i, t)

    print("\n=== INDIRECT TRIPLE ===")
    for i in range(len(triple)):
        print(f"P{i} -> {i}")


# MAIN
infix = input("Enter Infix Expression: ")
postfix = infix_to_postfix(infix)

print("Postfix:", postfix)

generate_icg(postfix)