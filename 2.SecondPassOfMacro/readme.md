# 🧪 Experiment 4: Pass-2 of Two Pass Macro Processor

---

## 🚀 How to Run the Program

### 🔹 C++ Version

1. Compile:

```bash
g++ SeconPassOfMacro.cpp -o macro2
```

2. Run:

```bash
./macro2
```

---

### 🔹 Python Version

```bash
python SeconPassOfMacro.py
```

---

## 📥 Sample Input (Conceptual)

Macro Definition (from Pass-1):

```text
RDBUFF &LINDEX &BUFADR &BUFLTH
CLEAR X
CLEAR A
LDT #4096
MEND
```

Macro Call:

```text
RDBUFF F1 BUFFER LENGTH
```

---

## 📤 Output

```text
CLEAR X
CLEAR A
LDT #4096
```

(With parameters substituted)

---

## 🧠 What You Are Doing

You are implementing **Pass-2 of Macro Processor**

### Pass-2:

* Expands macro calls
* Replaces parameters with actual values
* Generates final expanded source code

---

# 💻 Code Explanation

---

## 🔹 MNT (Macro Name Table)

Stores:

* Macro name
* Starting index in MDT

---

## 🔹 MDT (Macro Definition Table)

Stores:

* Macro body

---

## 🔹 PLA (Parameter List Array)

Stores:

* Formal parameters

---

## 🔹 Macro Expansion

```python
line.replace(PLA[j], actual_args[j])
```

* Replaces parameters with actual values

---

## 🔹 Expansion Process

1. Find macro in MNT
2. Go to MDT
3. Read lines until MEND
4. Replace parameters
5. Print expanded code

---

# 📚 Viva Concepts

---

## 🔹 What is Pass-2 of Macro Processor?

Expands macro calls into actual instructions.

---

## 🔹 What is Macro Expansion?

Replacing:

* Formal parameters → Actual arguments

---

## 🔹 Difference Between Pass-1 and Pass-2

| Pass-1          | Pass-2               |
| --------------- | -------------------- |
| Stores macros   | Expands macros       |
| Builds MNT, MDT | Uses them            |
| No output code  | Generates final code |

---

## 🔹 What is MDTP?

Macro Definition Table Pointer
Points to current MDT entry during expansion

---

## 🔹 Why Macro Processor?

* Reduces code repetition
* Improves readability
* Supports modular programming

---

# ✅ Conclusion

* Successfully expanded macro calls
* Replaced parameters correctly
* Generated final source code for assembler

---

## 💡 Viva Tip

If asked:

👉 “What does Pass-2 of Macro Processor do?”

Say:

> “Pass-2 expands macro calls by substituting actual arguments into the macro body stored in MDT using MNT and PLA.”

---
