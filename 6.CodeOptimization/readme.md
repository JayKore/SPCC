# 🧪 Experiment 8: Code Optimization (Basic Blocks & CFG)

---

## 🚀 How to Run the Program

### 🔹 C++ Version

1. Compile:

```bash
g++ CodeOptimization.cpp -o optimize
```

2. Run:

```bash
./optimize
```

---

### 🔹 Python Version

```bash
python CodeOptimization.py
```

---

## 📥 Sample Input

```text
1: a = b + c
2: if a < 10 goto 5
3: b = a + d
4: goto 6
5: c = a + e
6: end
```

---

## 📤 Output

* Basic Blocks
* Control Flow Graph (CFG)

---

## 🧠 What You Are Doing

You are implementing **Code Optimization phase**

* Identifying Basic Blocks
* Building Control Flow Graph

---

# 💻 Code Explanation

---

## 🔹 Basic Blocks

* Sequence of instructions with no jumps inside
* Execution is straight-line

---

## 🔹 Leader Identification

Leaders are:

1. First statement
2. Target of goto
3. Statement after goto

---

## 🔹 Block Formation

* Each leader starts a new block

---

## 🔹 Control Flow Graph (CFG)

* Nodes = Basic Blocks
* Edges = Flow of control

---

## 🔹 CFG Construction

* If goto → jump to block
* If conditional → 2 edges
* Else → next block

---

# 📚 Viva Concepts

---

## 🔹 What is Code Optimization?

Improves program efficiency without changing output.

---

## 🔹 Types

* Machine Independent
* Machine Dependent

---

## 🔹 What is Basic Block?

Straight-line code with no internal jumps.

---

## 🔹 What is CFG?

Graph showing flow between blocks.

---

## 🔹 Why Basic Blocks?

* Helps optimization
* Helps register allocation

---

## 🔹 Loop Optimization

* Invariant code
* Strength reduction
* Dead code elimination

---

## 🔹 Dead Code

Code whose result is never used.

---

# ✅ Conclusion

* Program divided into basic blocks
* CFG constructed correctly
* Useful for optimization

---

## 💡 Viva Tip

If asked:

👉 “What is basic block?”

Say:

> A basic block is a sequence of instructions executed linearly with no branching except at entry and exit.

---
