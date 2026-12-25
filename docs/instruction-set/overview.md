REJ-16 Instruction Set Architecture (ISA)

1. Introduction

The Instruction Set Architecture (ISA) defines the instructions that the REJ-16 processor can understand and execute.

It establishes the interface between software and the processor's hardware architecture. Programs written in REJ-16 assembly language will be translated into machine code that the processor can execute.

The ISA defines:

- Supported instructions and their operations.
- Instruction encoding and machine-code representation.
- Register usage.
- Addressing modes.
- Immediate values and operands.
- Instruction execution behavior.
- Memory access rules.
- Condition flags and control flow.

2. ISA Design Goals

The REJ-16 instruction set is designed around these goals:

1. Simplicity: instructions should be straightforward to understand and implement.
2. Consistency: similar instructions should follow predictable rules.
3. Extensibility: the instruction set should allow future expansion.
4. Efficiency: common operations should require as few instructions as practical.
5. Software compatibility: the assembler and simulator must follow the same ISA specification.
6. Hardware compatibility: the instruction set should eventually be implementable in a hardware description language such as Verilog.

3. Processor Characteristics

The initial REJ-16 ISA uses the following architectural properties:

Property| Specification
Architecture| REJ-16
Word size| 16 bits
General-purpose registers| 8
Register names| R0–R7
Address width| 16 bits
Addressable memory| 64 KiB
Memory organization| Unified
Byte ordering| Little-endian
Number representation| Two's complement for signed integers
Instruction execution| Fetch–Decode–Execute–Writeback

4. Instruction Categories

The ISA will organize instructions into the following categories.

4.1 Data Transfer

Instructions for moving data between registers, memory and immediate values.

Planned examples:

- MOV
- LOAD
- STORE
- PUSH
- POP

4.2 Arithmetic

Instructions for mathematical operations.

Planned examples:

- ADD
- SUB
- MUL
- DIV
- INC
- DEC

4.3 Logical and Bitwise

Instructions for Boolean and bit-level operations.

Planned examples:

- AND
- OR
- XOR
- NOT
- SHL
- SHR

4.4 Comparison

Instructions for comparing values and updating processor flags.

Planned example:

- CMP

4.5 Control Flow

Instructions that change the normal execution sequence.

Planned examples:

- JMP
- JZ
- JNZ
- JC
- JNC
- CALL
- RET

4.6 Processor Control

Instructions that control processor execution.

Planned examples:

- NOP
- HALT

These are planned instruction categories. Their exact behavior and encoding will be defined in subsequent ISA documents.

5. Registers and Operands

The ISA exposes eight general-purpose registers:

- R0
- R1
- R2
- R3
- R4
- R5
- R6
- R7

Each general-purpose register stores a 16-bit value.

Special-purpose registers include:

- PC — Program Counter
- SP — Stack Pointer
- IR — Instruction Register
- FLAGS — Status Flags
- MAR — Memory Address Register
- MDR — Memory Data Register

Instructions may use registers, memory addresses, or immediate values as operands, depending on the instruction format.

6. Addressing Modes

The initial ISA is expected to support these addressing modes:

1. Register addressing — an operand is stored in a register.
2. Immediate addressing — an operand is included in the instruction stream.
3. Direct addressing — an instruction specifies a memory address.
4. Register-indirect addressing — a register contains the memory address.
5. Relative addressing — a target is calculated relative to the program counter.

The exact operand formats and supported instructions for each mode will be specified in the addressing-modes document.

7. Instruction Encoding Strategy

Every instruction must have a defined binary representation.

The REJ-16 design will establish:

- Opcode identification.
- Operand identification.
- Register-field representation.
- Immediate-value representation.
- Instruction length.
- Extension-word handling where required.

A 16-bit instruction register does not require every instruction to fit into a single 16-bit word. The architecture may use variable-length instructions or additional instruction words for larger operands.

The final encoding must be unambiguous and must be implemented consistently by the assembler, simulator and future hardware design.

8. Assembly Language

REJ-16 will provide a human-readable assembly language.

Example syntax:

MOV R1, R2
ADD R1, R3
SUB R1, R4
CMP R1, R2
JZ finish
HALT

finish:
    NOP
    HALT

This example illustrates the intended assembly style. Exact syntax and instruction behavior will be finalized in the instruction definitions.

9. Machine-Code Translation

The REJ-16 assembler will translate assembly instructions into machine code.

The planned translation process is:

1. Read the assembly source.
2. Identify labels and instruction mnemonics.
3. Parse operands.
4. Validate registers and addressing modes.
5. Determine instruction sizes.
6. Resolve labels and addresses.
7. Encode instructions into binary words.
8. Produce a machine-code output file.

The simulator will load this output and execute it according to the ISA specification.

10. Flags and Conditional Execution

The processor maintains four principal status flags:

- Z — Zero
- C — Carry
- N — Negative
- V — Overflow

Instructions that modify flags must follow the behavior defined in the ALU specification.

Conditional branch instructions will use these flags to determine whether execution continues sequentially or transfers to another location.

11. ISA Compatibility

The following components must implement the same ISA rules:

- Assembly language specification.
- Assembler.
- Instruction decoder.
- CPU simulator.
- Debugger.
- Future Verilog implementation.

A change to instruction encoding or instruction behavior must be reflected in all affected components.

12. Future Extensions

Possible future ISA extensions include:

- Additional arithmetic instructions.
- More advanced bit manipulation.
- Interrupt and exception instructions.
- Input/output instructions.
- System-control instructions.
- Compiler support.
- Hardware-oriented optimization.

Extensions must preserve a clearly documented instruction format and avoid ambiguous encodings.

13. Related Documentation

- "docs/architecture/overview.md"
- "docs/architecture/cpu-architecture.md"
- "docs/architecture/registers.md"
- "docs/architecture/alu.md"
- "docs/architecture/control-unit.md"
- "docs/instruction-set/instructions.md"
- "docs/instruction-set/opcodes.md"
- "docs/instruction-set/addressing-modes.md"

14. Design Status

This document establishes the initial ISA design direction.

Instruction encodings, instruction lengths, operand formats and exact execution semantics must be finalized before implementing the assembler and CPU instruction decoder.