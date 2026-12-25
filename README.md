REJ-16 Documentation

Project: REJ-16
Full Name: Rejoice 16-bit Microprocessor Architecture
Architecture Version: 1.0
Project Status: Initial Development
Processor Type: 16-bit Custom Microprocessor
Primary Development Language: Python
Hardware Description Language: Verilog (planned)


1. Introduction

REJ-16 is an original 16-bit microprocessor architecture designed and developed as an independent computer engineering project.

The project aims to create a complete processor ecosystem, including its own:

- Processor architecture.
- Instruction Set Architecture (ISA).
- Register system.
- Arithmetic Logic Unit (ALU).
- Control unit.
- Memory architecture.
- Assembly language.
- Assembler.
- Machine-code execution engine.
- Processor simulator.
- Debugging environment.
- Hardware implementation.

The initial implementation will be developed as a software-based processor simulator using Python.

Future development will explore implementing the architecture in Verilog and deploying it on FPGA hardware.

2. Project Objectives

The primary objectives of REJ-16 are:

1. Design an original 16-bit processor architecture.
2. Develop a custom instruction set.
3. Implement arithmetic and logical operations.
4. Develop an independent register system.
5. Design a complete memory architecture.
6. Build an instruction decoding and execution engine.
7. Create a custom assembly language.
8. Develop an assembler that converts assembly instructions into machine code.
9. Build a processor simulator.
10. Implement debugging and performance-monitoring tools.
11. Develop input/output peripherals.
12. Explore hardware implementation using Verilog.
13. Eventually implement and test the architecture on FPGA hardware.

3. Core Architecture

The initial REJ-16 architecture will contain:

Component| Specification
Processor word size| 16 bits
Data width| 16 bits
Address width| 16 bits
Addressable memory| 64 KiB
General-purpose registers| 8
Register width| 16 bits
Arithmetic Logic Unit| 16-bit ALU
Instruction system| Custom ISA
Execution model| Fetch–Decode–Execute
Initial implementation| Python
Future hardware implementation| Verilog

The architecture will be modular to support future extensions.

4. Main Components

4.1 Processor Core

Responsible for executing instructions and coordinating processor operations.

4.2 Register System

Provides fast internal storage for data, addresses and processor state.

4.3 Arithmetic Logic Unit

Performs mathematical, logical and bit-manipulation operations.

4.4 Control Unit

Coordinates instruction execution and generates the necessary control signals.

4.5 Memory System

Provides program storage, data storage and stack operations.

4.6 Instruction Decoder

Interprets machine instructions and identifies the operations to execute.

4.7 Assembler

Converts REJ-16 assembly language into executable machine code.

4.8 Simulator

Provides an environment for executing and testing REJ-16 programs.

4.9 Debugger

Provides tools for inspecting registers, memory and processor execution.

5. Development Phases

Version| Development milestone
v0.1| Processor architecture and registers
v0.2| Arithmetic Logic Unit
v0.3| Instruction decoder
v0.4| Memory architecture
v0.5| Instruction execution engine
v0.6| Assembly language
v0.7| Assembler
v0.8| Processor simulator
v0.9| Debugger and peripherals
v1.0| Complete software-based processor
v2.0| Verilog implementation and FPGA exploration

6. Project Principles

REJ-16 will follow these engineering principles:

- Modular architecture.
- Well-defined instruction formats.
- Consistent documentation.
- Reproducible testing.
- Clear error handling.
- Maintainable source code.
- Extensible instruction architecture.
- Hardware-conscious design.
- Backward compatibility where practical.

7. Future Vision

The long-term vision is to transform REJ-16 from a software-based processor simulation into a hardware-implementable microprocessor architecture.

The project will explore processor design, assembly programming, digital logic, hardware description languages, FPGA development and semiconductor engineering.

---

REJ-16 — Designed from architecture to execution.