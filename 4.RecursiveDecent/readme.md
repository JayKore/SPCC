# 🧪 Experiment 6: Recursive Descent Parser (RDP)

---

## 🚀 How to Run the Program

### 🔹 C Version

1. Compile:

```bash id="c1h2">
gcc RecursiveDecent.c -o rdp
```

2. Run:

```bash id="c2h2">
./rdp
```

---

### 🔹 Python Version

```bash id="p1h2">
python RecursiveDecent.py
```

---

## 📥 Sample Input

```id="in1">
Number of productions: 2
S->aA
A->b
Start: S
Input string: ab
```

---

## 📤 Output

```id="out1">
S -> aA
  Match terminal a
  A -> b
    Match terminal b

String Accepted
```

---

## 🧠 What You Are Doing

You are implementing a **Recursive Descent Parser**

* It is a **Top-Down Parser**
* It builds parse tree using recursion
* It tries productions one by one (may backtrack)

---

# 💻 Code Explanation

---

## 🔹 1. Grammar Storage

```c id="g1">
lhs[i], rhs[i]
```

Stores productions

---

## 🔹 2. derive() Function

* Core recursive function
* Expands symbols

---

## 🔹 3. Terminal Handling

```c id="g2">
if(input[pos] == symbol)
```

Matches input character

---

## 🔹 4. Non-Terminal Handling

```c id="g3">
for each production
```

* Tries all productions
* Uses backtracking

---

## 🔹 5. Backtracking

* If one rule fails → try next
* Uses temporary position

---

## 🔹 6. Acceptance Condition

```c id="g4">
pos == length of input
```

---

# 📚 Viva Concepts

---

## 🔹 What is Recursive Descent Parser?

A top-down parser using recursion to match grammar.

---

## 🔹 What is Backtracking?

Trying alternate rules when one fails.

---

## 🔹 Top-Down Parsing

Starts from start symbol → expands to input

---

## 🔹 Limitation

* Cannot handle left recursion
* May require backtracking

---

## 🔹 Predictive Parser

* No backtracking
* Uses FIRST and FOLLOW

---

## 🔹 Difference from LL(1)

| RDP           | LL(1)           |
| ------------- | --------------- |
| May backtrack | No backtracking |
| Recursive     | Table-driven    |

---

# ✅ Conclusion

* Implemented Recursive Descent Parser
* Demonstrated parsing using recursion
* Verified input strings using grammar

---

## 💡 Viva Tip

If asked:

👉 “What is RDP?”

Say:

> Recursive Descent Parser is a top-down parsing technique where each non-terminal is implemented as a recursive function.

---