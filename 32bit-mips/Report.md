Eray Gümüşbaş 212010020094
Hüseyin Emre Duman 212010020041
Esra Nil Doğan 222010020053
Nesibe Nilay Coşar 212010020057

Project Report: Python MIPS Simulator with GUI
Introduction
This project focuses on building a Python-based MIPS Simulator with a graphical user interface (GUI). The simulator provides an interactive and visual way to load, execute, and debug assembly programs written in the MIPS assembly language. It is designed as an educational tool to help users understand key concepts of the MIPS architecture, including registers, instruction execution, and memory management.

Features
Assembly Code Loading:
Users can write or load MIPS assembly code directly into the GUI.
Interactive GUI:
A clean and user-friendly interface that visually displays the Instruction Memory, Data Memory, Machine Code, Register File, and Execution Trace.
Step-by-Step and Run Execution:
Supports both single-step instruction execution and running the entire program in one go.
Execution Trace:
Logs the instructions executed, along with updates to the registers and program counter.
Reset Functionality:
Allows users to clear all registers, memory, and program counters to restart the simulation.
Machine Code Visualization:
Converts MIPS assembly instructions into their 32-bit machine code representation for better understanding.

Implementation

Core Components
CPU Class:
Handles registers, program counter (PC), and memory operations.
Implements the core logic for parsing, executing, and managing MIPS instructions.
Instruction Handling:
Supports R-format, I-format, and J-format MIPS instructions, enabling users to test a wide variety of assembly programs.
Memory Management:
Includes instruction memory and data memory for simulating program execution and memory access.

Graphical User Interface
Framework:
Developed using Python's tkinter library for GUI components.
Key Components:
Displays Instruction Memory, Data Memory, Machine Code, Register File, and Execution Trace.
Interactive buttons for running, stepping, and resetting the simulation.

Error Handling
Validates assembly instructions for syntax and logical errors.
Displays error messages in the GUI for invalid memory access or unsupported operations.

Challenges
Instruction Parsing:
Handling various formats of MIPS assembly instructions while ensuring accurate execution.
GUI-State Synchronization:
Keeping the GUI in sync with the CPU's state during program execution required careful debugging and real-time updates.
Error Management:
Detecting and handling edge cases like invalid labels, memory overflows, and incorrect assembly syntax.

Conclusion
The Python MIPS Simulator successfully provides a comprehensive and interactive platform for learning MIPS assembly programming. With its visual and user-friendly interface, it offers an engaging way for students and developers to explore the workings of the MIPS architecture.
