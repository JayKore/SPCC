# 🧪 Experiment 9: LEX & YACC (Lexical Analyzer + Parser)

---

## 🚀 How to Run the Program

### 🔹 LEX + YACC (Linux / WSL)

1. Save files:

* `lexer.l`
* `parser.y`

---

### Step-by-step:

```bash
lex lexer.l
yacc -d parser.y
gcc lex.yy.c y.tab.c -ll -ly
./a.out
```

---

## 🔹 Python Version (Simulation)

```bash
python lex_yacc_sim.py
```

---

## 📥 Sample Input

```text
5 + 3 - 2
```

---

## 📤 Output

### LEX:

```text
Valid Identifier: var
Invalid Identifier: 2abc
```

### YACC:

```text
Result: 6
```

---

## 🧠 What You Are Doing

You are implementing:

* **Lexical Analysis (LEX)**
* **Syntax Analysis (YACC)**

---

# 💻 Code Explanation

---

## 🔹 LEX (Lexical Analyzer)

* Uses **regular expressions**
* Converts input → tokens

Example:

```
123 → NUMBER
var → IDENTIFIER
```

---

## 🔹 YACC (Parser)

* Uses grammar rules
* Validates syntax
* Evaluates expressions

---

## 🔹 Token Flow

```
Input → LEX → Tokens → YACC → Output
```

---

## 🔹 Sections in LEX

1. Definition
2. Rules
3. C Code

---

## 🔹 Sections in YACC

1. Declaration
2. Rules
3. Functions

---

# 📚 Viva Concepts

---

## 🔹 What is Lex?

Tool to generate lexical analyzer.

---

## 🔹 What is YACC?

Parser generator (LALR parser).

---

## 🔹 What is Token?

Smallest unit (identifier, number, operator)

---

## 🔹 Role of LEX

* Tokenization
* Pattern matching

---

## 🔹 Role of YACC

* Syntax checking
* Parse tree generation

---

## 🔹 What is yyparse()?

Main parsing function.

---

## 🔹 What is yylex()?

Calls lexer to get tokens.

---

## 🔹 LEX vs YACC

| LEX             | YACC           |
| --------------- | -------------- |
| Tokenizer       | Parser         |
| Uses regex      | Uses grammar   |
| Produces tokens | Produces parse |

---

# ✅ Conclusion

* LEX converts input into tokens
* YACC validates syntax and evaluates
* Together they form compiler front-end

---

## 💡 Viva Tip

If asked:

👉 “Difference between Lex and Yacc?”

Say:

> Lex performs lexical analysis (tokenization), while Yacc performs syntax analysis using grammar rules.

---
