# 🧪 Experiment 1: Pass-1 of Two Pass Assembler

---

## 🚀 How to Run the Program

1. Run the Python file:

```bash
python assembler_pass1.py
```

2. Enter the assembly program **line by line**.

3. Type `END` to stop input.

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

## 📤 What the Program Outputs

The program will generate:

* Intermediate Code (IC)
* Symbol Table (ST)
* Literal Table (LT)
* Machine Opcode Table (MOT)
* Pseudo Opcode Table (POT)

---

## 🧠 What You Are Actually Doing

You are implementing **Pass-1 of a Two Pass Assembler**.

### Pass-1 does:

* Assign memory addresses using **Location Counter (LC)**
* Store labels in **Symbol Table**
* Store constants in **Literal Table**
* Generate **Intermediate Code**

---

# 💻 Code Explanation (Simple)

### 🔹 1. Tables Initialization

* **MOT** → Stores machine instructions and opcodes
* **POT** → Stores assembler directives
* **REG** → Stores register codes

---

### 🔹 2. Input Handling

```python
while True:
    line = input()
```

* Takes input line by line
* Stops when `END` is entered

---

### 🔹 3. START Handling

```python
if parts[0] == "START":
    LC = int(parts[1])
```

* Initializes **Location Counter (LC)**

---

### 🔹 4. Label Handling

```python
if parts[0] not in MOT and parts[0] not in POT:
```

* If first word is not opcode → it's a **label**
* Stored in Symbol Table with current LC

---

### 🔹 5. Instruction Processing

```python
if opcode in MOT:
```

* Checks instruction in MOT
* Generates Intermediate Code
* Updates LC

---

### 🔹 6. Literal Handling

```python
if op.startswith("="):
```

* Detects literals like `='5'`
* Stores them in Literal Table

---

### 🔹 7. DS / DC Handling

* **DS** → Reserve memory
* **DC** → Define constant

---

### 🔹 8. END Handling

```python
elif opcode == "END":
```

* Stops processing
* Marks end of program

---

# 📚 Important Concepts (Viva Prep)

---

## 🔹 What is an Assembler?

An assembler converts:

* **Assembly Language → Machine Code**

---

## 🔹 What is Two Pass Assembler?

### Pass-1:

* Builds Symbol Table & Literal Table
* Generates Intermediate Code

### Pass-2:

* Generates final Machine Code

---

## 🔹 What is Location Counter (LC)?

* Keeps track of memory address of each instruction
* Gets updated after every instruction

---

## 🔹 What is MOT?

**Machine Opcode Table**

Stores:

* Mnemonic (ADD, MOV)
* Opcode
* Instruction type

---

## 🔹 What is POT?

**Pseudo Opcode Table**

Contains directives:

* START
* END
* DS
* DC

These do NOT generate machine code.

---

## 🔹 What is Symbol Table (ST)?

Stores:

* Labels (like LOOP, ONE)
* Their memory addresses

---

## 🔹 What is Literal Table (LT)?

Stores:

* Constants written in program (like ='5')
* Assigned addresses later

---

## 🔹 What is Intermediate Code (IC)?

* Representation between source code and machine code
* Used in Pass-2

---

## 🔹 Why Two Pass Assembler?

Because:

* Some symbols are used **before definition**
* Pass-1 collects them
* Pass-2 resolves them

---

# ✅ Conclusion

* Successfully implemented Pass-1 of assembler
* Generated Symbol Table, Literal Table and Intermediate Code
* Understood how assembly programs are processed internally

---

## 💡 Tip for Viva

If they ask:

> “What does Pass-1 do?”

Say:

> “Pass-1 assigns addresses using LC, builds symbol and literal tables, and generates intermediate code without producing machine code.”

---