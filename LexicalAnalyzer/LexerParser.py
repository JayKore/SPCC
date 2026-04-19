# SIMPLE LEX + PARSER SIMULATION

import re

def lexer(input_str):
    tokens = []
    for token in input_str.split():
        if re.match(r'^[a-zA-Z_]\w*$', token):
            tokens.append(("IDENTIFIER", token))
        elif token.isdigit():
            tokens.append(("NUMBER", token))
        elif token in ['+', '-']:
            tokens.append(("OPERATOR", token))
    return tokens


def parser(expr):
    try:
        result = eval(expr)
        return result
    except:
        return "Error"


# MAIN
inp = input("Enter expression: ")

print("\nTOKENS:")
for t in lexer(inp):
    print(t)

print("\nRESULT:", parser(inp))