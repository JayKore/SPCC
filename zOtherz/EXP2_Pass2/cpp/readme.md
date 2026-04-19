# 🧪 Experiment 2: Pass-2 of Two Pass Assembler

---

## 🚀 How to Run the Program

1. Compile the code:

```bash
g++ pass2.cpp -o pass2
```

2. Run:

```bash
./pass2
```

3. Enter assembly program line by line
4. Type `END` to stop input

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

Program will display:

* Symbol Table (ST)
* Literal Table (LT)
* Intermediate Code (ICT)
* Final Machine Code

---

## 🧠 What You Are Doing

You are implementing **Pass-2 of Two Pass Assembler**

### Pass-2 does:

* Uses Symbol Table and Literal Table
* Converts Intermediate Code into Machine Code
* Resolves addresses of symbols and literals

---

# 💻 Code Explanation (Simple)

---

## 🔹 1. Data Structures

* **MOT** → Stores opcode and instruction length
* **REG** → Stores register codes
* **ST** → Symbol Table
* **LT** → Literal Table
* **ICT** → Intermediate Code Table

---

## 🔹 2. pass1() Function

* Reads program
* Builds:

  * Symbol Table
  * Literal Table
  * Intermediate Code

---

## 🔹 3. Literal Address Assignment

```cpp
int lit_addr = LC;
```

* Assigns memory addresses to literals after instructions

---

## 🔹 4. pass2() Function

* Converts Intermediate Code → Machine Code

```cpp
string opcode = MOT[instr.mnemonic].opcode;
```

* Gets opcode

```cpp
addr = ST[instr.operand];
```

* Resolves symbol address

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

Pass-2 generates **final machine code** using:

* Symbol Table
* Literal Table
* Intermediate Code

---

## 🔹 Difference Between Pass-1 and Pass-2

| Pass-1            | Pass-2                  |
| ----------------- | ----------------------- |
| Builds tables     | Uses tables             |
| Assigns addresses | Generates machine code  |
| No final output   | Final executable output |

---

## 🔹 What is Intermediate Code?

* Temporary representation
* Used to simplify code generation in Pass-2

---

## 🔹 Why Literal Table?

* Stores constants like ='5'
* Address assigned later

---

## 🔹 Why Symbol Table?

* Stores labels and addresses
* Used to resolve references

---

## 🔹 What is MOT?

Machine Opcode Table
Maps instruction → opcode

---

## 🔹 Role of Pass-2

* Converts symbolic code → numeric machine code
* Resolves forward references

---

# ✅ Conclusion

* Pass-1 builds required tables
* Pass-2 uses them to generate machine code
* Ensures correct address resolution

---

## 💡 Viva Tip

If asked:

👉 “What does Pass-2 do?”

Say:

> “Pass-2 generates final machine code by using Symbol Table, Literal Table and Intermediate Code created in Pass-1.”

---