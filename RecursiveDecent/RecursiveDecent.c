#include <stdio.h>
#include <string.h>

#define MAX 20

char lhs[MAX][10], rhs[MAX][50];
int n;
char start;
char input[50];
int indent = 0;

/* Print indentation for parse tree */
void printIndent() {
    for (int i = 0; i < indent; i++)
        printf("  ");
}

/* Recursive derive function */
int derive(char symbol, int *pos) {

    // If terminal
    if (!(symbol >= 'A' && symbol <= 'Z')) {
        if (input[*pos] == symbol) {
            printIndent();
            printf("Match terminal %c\n", symbol);
            (*pos)++;
            return 1;
        }
        return 0;
    }

    // Try all productions for this non-terminal
    for (int i = 0; i < n; i++) {
        if (lhs[i][0] == symbol) {

            int tempPos = *pos;

            printIndent();
            printf("%c -> %s\n", symbol, rhs[i]);

            indent++;

            int success = 1;

            for (int j = 0; j < strlen(rhs[i]); j++) {
                if (!derive(rhs[i][j], &tempPos)) {
                    success = 0;
                    break;
                }
            }

            indent--;

            if (success) {
                *pos = tempPos;
                return 1;
            }
        }
    }

    return 0;
}

int main() {

    int pos = 0;

    printf("Enter number of productions: ");
    scanf("%d", &n);

    printf("Enter productions (Example S->aA):\n");

    for (int i = 0; i < n; i++) {
        scanf("%s", lhs[i]);
        strcpy(rhs[i], strchr(lhs[i], '>') + 1);
        lhs[i][1] = '\0';
    }

    printf("Enter start symbol: ");
    scanf(" %c", &start);

    printf("Enter input string: ");
    scanf("%s", input);

    printf("\n===== PARSING STEPS =====\n\n");

    if (derive(start, &pos) && pos == strlen(input))
        printf("\nString Accepted\n");
    else
        printf("\nString Rejected\n");

    return 0;
}