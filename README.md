# Python
# Python Interview Notes - Theory & Concepts 📚

This README contains **Python core theory** and concepts, explained in a **topic-wise manner**, perfect for quick **pre-interview revision**.

---

## 1️⃣ Python Overview

- Python is a **high-level, interpreted, dynamically-typed programming language**.
- Developed by **Guido van Rossum** in 1991.
- Key features:
  - Easy to read and write
  - Supports multiple programming paradigms: **Procedural, OOP, Functional**
  - Automatic **memory management**
  - Large standard library

---

## 2️⃣ How Python Works

1. **Interpreter**:
   - Python code is executed by an **interpreter**, line by line.
   - No compilation to machine code required before running.
   - Example:
     ```bash
     python my_file.py
     ```
2. **Compilation Process (Behind the Scenes)**:
   - Python first **compiles source code (`.py`) into bytecode (`.pyc`)**.
   - Bytecode is executed by **Python Virtual Machine (PVM)**.
   - This is why Python is **platform-independent**.

---

## 3️⃣ How to Run Python Code

1. **Interactive Mode (REPL)**:
   - Open terminal/command prompt and type `python`.
   - Type commands line by line.
   - Quick testing and debugging.

2. **Script Mode**:
   - Write code in a `.py` file.
   - Run from terminal:  
     ```bash
     python my_script.py
     ```

3. **IDE/Editor**:
   - Use VSCode, PyCharm, Jupyter Notebook, etc.
   - Write, edit, and run code easily.

---

## 4️⃣ Python Basics (Topic-wise)

| Topic                  | Description |
|------------------------|-------------|
| **Data Types**          | int, float, complex, str, bool, None, list, tuple, dict, set, frozenset |
| **Variables**           | Store values; dynamic typing; multiple assignment; swapping |
| **Operators**           | Arithmetic, Comparison, Logical, Assignment, Membership, Identity |
| **Loops & Conditions**  | if, elif, else; for loop; while loop; break, continue, pass |
| **Functions**           | Reusable code blocks, `def` keyword, arguments, return values, lambda |

---

## 5️⃣ Object-Oriented Programming (OOP)

- **Class**: Blueprint for objects
- **Object**: Instance of class
- **Key concepts**:
  - **Inheritance**: Child inherits parent properties/methods
  - **Encapsulation**: Private variables, getter/setter methods
  - **Polymorphism**: Same method, different behavior
  - **Abstraction**: Hiding implementation details

---

## 6️⃣ Advanced Python

- **Decorators**: Modify function behavior without changing code
- **Generators**: Memory-efficient iterables using `yield`
- **Context Managers**: Manage resources using `with` statement

---

## 7️⃣ Python Compilation & Execution Flow

1. `.py` file → **source code**
2. Interpreter → **compiles to bytecode (`.pyc`)**
3. Python Virtual Machine (PVM) executes bytecode
4. Output displayed in terminal/IDE

**Key Point:** Python is **interpreted**, but **compiles to bytecode** before execution.

---

## 8️⃣ Tips for Interview

- Understand **difference between interpreted vs compiled** languages
- Be able to explain **how Python executes code**
- Know **basic data types, OOP concepts, advanced topics**
- Practice **small examples** for each topic
- Always know **how to run Python code** in terminal and IDE

---

## 9️⃣ References

- [Official Python Documentation](https://docs.python.org/3/)
- [Python Wiki](https://wiki.python.org/moin/)
