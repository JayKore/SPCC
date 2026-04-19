# 🚀 System Programming and Compiler Construction (SPCC) Lab

This repository contains all practical implementations for **SPCC Laboratory (Semester 6)** including:

* Assembler (Pass 1 & Pass 2)
* Macro Processor (Pass 1 & Pass 2)
* Lexical Analyzer (LEX)
* Recursive Descent Parser
* Intermediate Code Generation (ICG)
* Code Optimization (Basic Blocks + CFG)
* LEX & YACC Implementation

---

# 📌 Repository Structure

```bash
SPCC/
│
├── 1_Pass1_Assembler/
├── 2_Pass2_Assembler/
├── 3_Macro_Pass1/
├── 4_Macro_Pass2/
├── 5_Recursive_Descent_Parser/
├── 6_Intermediate_Code_Generation/
├── 7_Code_Optimization/
├── 8_Lex_Yacc/
│
└── README.md
```

---

# 🧠 What This Repository Covers

This repo implements major **compiler phases**:

| Phase             | Experiment                      |
| ----------------- | ------------------------------- |
| Lexical Analysis  | LEX                             |
| Syntax Analysis   | Recursive Descent Parser / YACC |
| Intermediate Code | ICG                             |
| Optimization      | Basic Blocks + CFG              |
| System Software   | Assembler + Macro Processor     |

---

# ⚙️ How to Run Programs

---

## 🔹 Python Programs

```bash
python filename.py
```

---

## 🔹 C Programs

```bash
gcc filename.c -o output
./output
```

---

## 🔹 C++ Programs

```bash
g++ filename.cpp -o output
./output
```

---

## 🔹 LEX & YACC

```bash
lex file.l
yacc -d file.y
gcc lex.yy.c y.tab.c -ll -ly
./a.out
```

---

# 📥 Input Format (IMPORTANT)

Each program expects **specific input format**.

### Example (Assembler)

```text
START 100
MOVER AREG, ='5'
ADD BREG, ONE
ONE DS 1
END
```

---

### Example (ICG)

```text
(a+b*c)/(a-b*c)
```

---

### Example (Optimization)

```text
1: a = b + c
2: if a < 10 goto 5
3: b = a + d
```

---

# 📤 Output Includes

Depending on experiment:

* Symbol Table (ST)
* Literal Table (LT)
* Intermediate Code (IC)
* Machine Code
* Macro Expansion
* Parse Tree / Parsing Steps
* Three Address Code
* Basic Blocks
* Control Flow Graph (CFG)

---

# 🎯 Objective of Repository

This repository helps students:

* Understand **how compilers work internally**
* Learn **real implementation of each phase**
* Prepare for **SPCC practical exams and viva**
* Practice **input-output based programming**

---

# 📚 Key Concepts Covered

* Two Pass Assembler
* Macro Processing
* Tokenization
* Parsing Techniques
* FIRST & FOLLOW (indirectly)
* Three Address Code
* Quadruple & Triple
* Basic Blocks & CFG
* Code Optimization Techniques

---

# ⚠️ Limitations

* Programs handle **basic inputs only**
* Not full industrial compiler implementations
* Designed for **academic understanding**

---

# 💡 Viva Preparation (VERY IMPORTANT)

### You MUST know:

* Difference between Pass 1 and Pass 2
* What is Symbol Table / Literal Table
* What is Macro Expansion
* What is Token
* Difference between Lex and Yacc
* What is Recursive Descent Parsing
* What is Intermediate Code
* What is Basic Block and CFG

---

# 🔥 Quick Revision Tip

Think like this:

```text
Input Code → Tokens → Parse → Intermediate Code → Optimize → Machine Code
```

---

# 🏁 Conclusion

This repository provides a **complete pipeline of compiler design and system programming concepts**, implemented through practical experiments.

It serves as:

* 📘 Study material
* 💻 Lab reference
* 🎓 Viva preparation guide

---

# 👨‍💻 Author

Maintained by: **Jay Kore**

---

# ⭐ If this helped you

Star ⭐ the repo and use it for your SPCC prep 🚀
