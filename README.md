I named this after someone i admire ❤️

# 8Bit ALU in Python

A simple 8-bit ALU (Arithmetic Logic Unit) emulator written in Python.
This project is designed to help me understand how low-level CPU operations and logic units work.

# Features

* 8-bit data handling (0–255 range)
* Arithmetic operations:

  * Addition (ADD)
  * Subtraction (SUB)
* Logical operations:

  * AND
  * OR
  * XOR
  * NOT
* Bit shifting:

  * Left shift (SHL)
  * Right shift (SHR)
* CPU-like status flags:

  * Z (Zero)
  * S (Sign)
  * C (Carry)
  * V (Overflow)

# Purpose

This project is built as a part of my hobby for me to understand these things better:

* CPU architecture basics
* ALU behavior
* Bitwise operations
* Flag systems in processors

# Usage

```python
alu = ALU8Bit()

result = alu.execute(0, 10, 5)  # ADD operation
print(result)

print(alu.get_flags())
```

# Opcode Table

* 0 → ADD
* 1 → SUB
* 2 → AND
* 3 → OR
* 4 → XOR
* 5 → NOT
* 6 → SHL
* 7 → SHR

# Requirements

* Python 3.x

# Developer Note

This is a simplified CPU model, not a real hardware implementation.

Bye <3
