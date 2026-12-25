REJ-16 Technical Specifications

1. Project Overview

REJ-16 is a custom 16-bit microprocessor architecture being developed from the ground up.

The initial implementation will be a software-based processor simulator written in Python.

The long-term objective is to develop a complete processor ecosystem, including an assembler, debugger, hardware description and potential FPGA implementation.

2. Core Architecture

Specification| Value
Processor name| REJ-16
Architecture type| 16-bit
Word size| 16 bits
Data width| 16 bits
Address width| 16 bits
Address space| 64 KiB
Memory organization| Von Neumann
Byte ordering| Little-endian
General-purpose registers| 8
General-purpose register width| 16 bits
Special-purpose registers| 6
Instruction register| 16 bits
Initial implementation language| Python
Future hardware language| Verilog

3. Register Specifications

General-Purpose Registers

Register| Width| Purpose
R0| 16 bits| General-purpose
R1| 16 bits| General-purpose
R2| 16 bits| General-purpose
R3| 16 bits| General-purpose
R4| 16 bits| General-purpose
R5| 16 bits| General-purpose
R6| 16 bits| General-purpose
R7| 16 bits| General-purpose

Special-Purpose Registers

Register| Width| Purpose
PC| 16 bits| Program Counter
SP| 16 bits| Stack Pointer
IR| 16 bits| Instruction Register
FLAGS| 4 bits| Processor status flags
MAR| 16 bits| Memory Address Register
MDR| 16 bits| Memory Data Register

4. Status Flags

REJ-16 initially defines four status flags:

Flag| Name| Meaning
Z| Zero| Result is zero
C| Carry| Carry or no-borrow status
N| Negative| Result has its sign bit set
V| Overflow| Signed arithmetic overflow

For subtraction, C is set when no unsigned borrow occurs.

5. Arithmetic Specifications

The ALU initially supports:

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Increment.
- Decrement.

Arithmetic register results are 16 bits.

Multiplication initially retains the lower 16 bits of the mathematical product.

Division initially uses unsigned integer division and raises an exception for division by zero.

6. Logical Specifications

The ALU initially supports:

- AND.
- OR.
- XOR.
- NOT.
- Logical shift left.
- Logical shift right.

Shift counts range from 0 to 15.

Logical operations must follow the documented flag-update rules.

7. Memory Specifications

Property| Value
Total memory| 65,536 bytes
Capacity| 64 KiB
Lowest address| 0x0000
Highest address| 0xFFFF
Byte access| Supported
Word access| Supported
Byte ordering| Little-endian
Architecture| Unified memory

8. Instruction Set

The initial planned instruction categories include:

- Data transfer.
- Arithmetic.
- Logical and bitwise.
- Comparison.
- Control flow.
- Processor control.

The planned instructions include MOV, LOAD, STORE, PUSH, POP, ADD, SUB, MUL, DIV, INC, DEC, AND, OR, XOR, NOT, SHL, SHR, CMP, JMP, JZ, JNZ, JC, JNC, CALL, RET, NOP and HALT.

The exact binary encoding must be finalized before implementation.

9. Instruction Execution

The processor follows a Fetch–Decode–Execute–Writeback sequence.

The Control Unit coordinates instruction execution and communication between processor components.

Instructions may contain extension words, so PC advancement depends on the complete instruction length.

10. Memory Map

The proposed memory regions are:

Region| Address Range
System Reserved| 0x0000–0x00FF
Interrupt Vector Table| 0x0100–0x01FF
Program Memory| 0x0200–0x7FFF
Data Memory| 0x8000–0xEFFF
Stack Region| 0xF000–0xFEFF
Reserved| 0xFF00–0xFFFF

11. Initial Software Components

The first software implementation will contain:

1. Register system.
2. ALU.
3. Memory system.
4. Control Unit.
5. Instruction decoder.
6. CPU execution engine.
7. Assembly language parser.
8. Assembler.
9. Program loader.
10. Debugger.
11. Test suite.

12. Development Technologies

Technology| Purpose
Python| Initial processor simulator
GitHub| Source control and documentation
Termux| Android development environment
pytest| Automated testing
Verilog| Future hardware description
FPGA tools| Future hardware testing

13. Design Principles

REJ-16 development will follow these principles:

- Correctness before optimization.
- Clearly documented behavior.
- Modular software architecture.
- Consistent instruction encoding.
- Reproducible tests.
- Hardware-aware design.
- Backward compatibility where practical.

14. Future Capabilities

Potential future developments include:

- Interrupts and exceptions.
- Timers and counters.
- GPIO.
- Memory-mapped peripherals.
- Advanced debugging.
- Performance monitoring.
- Instruction pipelining.
- Cache architecture.
- FPGA implementation.
- Hardware prototyping.

These are planned capabilities, not features of the initial simulator.

15. Design Status

This document summarizes the current REJ-16 design proposal.

Any unresolved architectural decisions must be finalized before implementation. The technical specification will be updated as the architecture becomes more precise.