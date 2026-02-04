# MIPS Simulator

## Description
A simple MIPS simulator with a GUI interface that supports basic MIPS instructions and provides step-by-step execution capabilities.

## Requirements
- Python 3.x
- Tkinter library (pre-installed with Python)

## Installation
1. Ensure Python 3.x is installed on your system.
2. Clone or download this repository.
3. Run the simulator script directly:
   ```bash
   python simulator.py

R-Format
* add rd, rs, rt
* sub rd, rs, rt
* and rd, rs, rt
* or rd, rs, rt
* slt rd, rs, rt
* sll rd, rt, shamt
* srl rd, rt, shamt

I-Format
* addi rt, rs, imm
* lw rt, offset(rs)
* sw rt, offset(rs)
* beq rs, rt, label
* bne rs, rt, label

J-Format
* j target
* jal target
* jr rs

## Example Code
main:
    addi $s0, $zero, 10
    addi $s1, $zero, 5
    add $t0, $s0, $s1
    sub $t1, $s0, $s1
    and $t2, $s0, $s1
    or $t3, $s0, $s1
    slt $t4, $s1, $s0
    slt $t5, $s0, $s1
    addi $s2, $zero, 8
    sll $t6, $s2, 2
    srl $t7, $s2, 1
    addi $s3, $zero, 100
    sw $s3, 0($zero)
    lw $t8, 0($zero)
    beq $s0, $s0, branch_target
    addi $t0, $zero, 1
branch_target:
    addi $t0, $zero, 2
    bne $s0, $s1, branch_target2
    addi $t1, $zero, 1
branch_target2:
    addi $t1, $zero, 2
    j jump_target
    addi $t0, $zero, 1
jump_target:
    jal procedure
    j end
procedure:
    addi $v0, $zero, 100
    jr $ra
end:

## User Interface Requirements

* Command-line interface for loading and executing programs
* Step-by-step execution mode
* Register state display
* Memory state display
* Program execution trace capability
