# 🧪 Experiment 2: Pass-2 of Two Pass Assembler (Python)

---

## 🚀 How to Run the Program

1. Run the Python file:

```bash
python pass2.py
```

2. Enter assembly program line by line
3. Type `END` to stop input

---

## 📥 Sample Input

```
START 100
MOVER AREG, ='5'
ADD BREG, ONE
SUB CREG, ='1'
ONE DS 1
END
```

---

## 📤 Output

Program generates:

* Symbol Table (ST)
* Literal Table (LT)
* Intermediate Code (IC)
* Final Machine Code

---

## 🧠 What You Are Doing

You are implementing **Pass-2 of a Two Pass Assembler**

### Pass-2:

* Uses Symbol Table and Literal Table
* Converts intermediate instructions into machine code
* Resolves addresses of symbols and literals

---

# 💻 Code Explanation (Simple)

---

## 🔹 1. Tables

* **MOT** → Instruction → Opcode
* **REG** → Register → Code
* **Symbol Table** → Stores labels
* **Literal Table** → Stores constants

---

## 🔹 2. pass1()

* Reads program
* Creates:

  * Symbol Table
  * Literal Table
  * Intermediate Code

---

## 🔹 3. Literal Handling

```
if operand.startswith("="):
```

* Detects literals like ='5'
* Stores them for later address assignment

---

## 🔹 4. pass2()

* Converts intermediate code into machine code

```
opcode = MOT[mnemonic][0]
```

* Gets opcode

```
addr = symbol_table[operand]
```

* Resolves address

---

## 🔹 5. Machine Code Format

```
LC : OPCODE REGISTER ADDRESS
```

Example:

```
100: 04 01 105
```

---

# 📚 Important Concepts (Viva Prep)

---

## 🔹 What is Pass-2?

Pass-2 generates final machine code using:

* Symbol Table
* Literal Table
* Intermediate Code

---

## 🔹 Why Two Pass Assembler?

Because:

* Symbols may be used before declaration
* Pass-1 collects them
* Pass-2 resolves them

---

## 🔹 What is Symbol Table?

Stores:

* Labels
* Memory addresses

---

## 🔹 What is Literal Table?

Stores:

* Constants like ='5'
* Assigned memory later

---

## 🔹 What is Intermediate Code?

* Bridge between source and machine code
* Used in Pass-2

---

## 🔹 Role of MOT

Maps instruction → opcode

---

## 🔹 Role of Pass-2

* Generates machine code
* Resolves addresses
* Produces final output

---

# ✅ Conclusion

* Pass-1 builds tables
* Pass-2 uses them to generate machine code
* Ensures correct translation

---

## 💡 Viva Tip

If asked:

👉 “What is Pass-2?”

Say:

> “Pass-2 generates final machine code by resolving symbols and literals using tables created in Pass-1.”

---
