# 🧪 Experiment 7: Intermediate Code Generation (ICG)

---

## 🚀 How to Run the Program

### 🔹 C Version

1. Compile:

```bash
gcc IntermediateCodeGen.c -o icg
```

2. Run:

```bash
./icg
```

---

### 🔹 Python Version

```bash
python IntermediateCodeGen.py
```

---

## 📥 Sample Input

```text
(a+b*c)/(a-b*c)
```

---

## 📤 Output

* Postfix Expression
* Three Address Code
* Quadruple Representation
* Triple Representation
* Indirect Triple

---

## 🧠 What You Are Doing

You are implementing **Intermediate Code Generation phase**

* Converts expression → machine independent code
* Helps in optimization and portability

---

# 💻 Code Explanation

---

## 🔹 1. Infix to Postfix

* Converts expression using stack
* Maintains precedence

---

## 🔹 2. Three Address Code (3AC)

```text
T1 = b * c
T2 = a + T1
```

* Breaks expression into small steps

---

## 🔹 3. Quadruple

Format:

```
(op, arg1, arg2, result)
```

Example:

```
(*, b, c, T1)
```

---

## 🔹 4. Triple

Format:

```
(op, arg1, arg2)
```

* Uses index instead of temp variables

---

## 🔹 5. Indirect Triple

* Uses pointers
* Allows code reordering

---

# 📚 Viva Concepts

---

## 🔹 What is Intermediate Code?

Machine-independent representation of program.

---

## 🔹 Why ICG?

* Portability
* Optimization
* Easier code generation

---

## 🔹 Types of ICG

1. Postfix
2. Three Address Code
3. Quadruple
4. Triple
5. Indirect Triple

---

## 🔹 What is Three Address Code?

Statement with max 3 operands:

```
x = y op z
```

---

## 🔹 Difference

| Quadruple           | Triple            |
| ------------------- | ----------------- |
| Uses temp variables | Uses index        |
| Easy to rearrange   | Hard to rearrange |

---

## 🔹 Syntax Tree

* Tree representation of expression
* Operators = nodes
* Operands = leaves

---

# ✅ Conclusion

* Successfully generated intermediate code
* Preserved operator precedence
* Represented expression in multiple formats

---

## 💡 Viva Tip

If asked:

👉 “Why intermediate code?”

Say:

> It makes compiler machine-independent and allows optimization before final code generation.

---
