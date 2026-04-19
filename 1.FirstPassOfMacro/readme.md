# 🧪 Experiment 3: Pass-1 of Two Pass Macro Processor

---

## 🚀 How to Run the Program

### 🔹 C++ Version

1. Compile:

```bash
g++ FirstPassMacro.cpp -o macro
```

2. Run:

```bash
./macro
```

---

### 🔹 Python Version

```bash
python FirstPassMacro.py
```

---

## 📥 Sample Input

```
MACRO
RDBUFF &LINDEX &BUFADR &BUFLTH
CLEAR X
CLEAR A
LDT #4096
MEND
END
```

---

## 📤 Output

Program generates:

* Macro Name Table (MNT)
* Macro Definition Table (MDT)
* Parameter List Array (PLA)

---

## 🧠 What You Are Doing

You are implementing **Pass-1 of Macro Processor**

### Pass-1:

* Detects macro definitions
* Stores macro name
* Stores macro body
* Stores parameters

---

# 💻 Code Explanation

---

## 🔹 MNT (Macro Name Table)

Stores:

* Macro name
* Index of MDT

---

## 🔹 MDT (Macro Definition Table)

Stores:

* Macro body line by line

---

## 🔹 PLA (Parameter List Array)

Stores:

* Parameters like &ARG

---

## 🔹 MACRO Detection

```
if parts[0] == "MACRO"
```

Starts macro definition

---

## 🔹 MEND Handling

Ends macro definition and stops storing

---

## 🔹 Header Processing

First line after MACRO:

* Stored in MNT
* Parameters stored in PLA

---

# 📚 Viva Concepts

---

## 🔹 What is a Macro?

A macro is a shorthand representation of instructions.

---

## 🔹 What is Macro Processor?

Replaces macro calls with actual code.

---

## 🔹 Pass-1 of Macro Processor

* Identifies macro definitions
* Builds tables (MNT, MDT, PLA)

---

## 🔹 MNT

Stores macro names and pointers.

---

## 🔹 MDT

Stores macro body.

---

## 🔹 PLA

Stores parameters.

---

## 🔹 Why Two Pass?

* Pass-1 → store macros
* Pass-2 → expand macros

---

# ✅ Conclusion

* Successfully processed macro definitions
* Generated MNT, MDT, PLA
* Prepared for macro expansion

---

## 💡 Viva Tip

If asked:

“What does Pass-1 do?”

Say:

> It processes macro definitions and stores them in MNT, MDT and PLA for expansion in Pass-2.
