#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>
#include <string.h>

#define MAX 100

char stack[MAX];
int top = -1;

void push(char item) { stack[++top] = item; }
char pop() { return stack[top--]; }

int precedence(char symbol) {
    if(symbol == '+' || symbol == '-') return 1;
    if(symbol == '*' || symbol == '/') return 2;
    if(symbol == '^') return 3;
    return 0;
}

void infixToPostfix(char infix[], char postfix[]) {
    int i, j = 0;
    char symbol;
    top = -1;

    for(i = 0; infix[i] != '\0'; i++) {
        symbol = infix[i];

        if(isalnum(symbol))
            postfix[j++] = symbol;

        else if(symbol == '(')
            push(symbol);

        else if(symbol == ')') {
            while(stack[top] != '(')
                postfix[j++] = pop();
            pop();
        }

        else {
            while(top != -1 && precedence(stack[top]) >= precedence(symbol))
                postfix[j++] = pop();
            push(symbol);
        }
    }

    while(top != -1)
        postfix[j++] = pop();

    postfix[j] = '\0';
}

/* ---------- MAIN ---------- */

int main() {
    char infix[MAX], postfix[MAX];

    printf("Enter Infix Expression: ");
    scanf("%s", infix);

    infixToPostfix(infix, postfix);

    printf("\nPostfix Expression: %s\n", postfix);

    return 0;
}