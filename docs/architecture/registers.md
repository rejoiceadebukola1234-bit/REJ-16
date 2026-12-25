REJ-16 Register Architecture

Project: REJ-16
Document: Register Architecture Specification
Version: 1.0
Status: Initial Design

---

1. Introduction

The REJ-16 register system provides fast internal storage for processor data, addresses, instructions and execution state.

Registers are essential to processor execution because they allow the CPU to temporarily store values without repeatedly accessing memory.

The initial REJ-16 architecture uses eight general-purpose registers and six special-purpose registers.

All architectural registers are 16 bits wide, except the individual status flags, which are single-bit values.

2. General-Purpose Registers

REJ-16 provides eight general-purpose registers.

Register| Width| Reset Value
R0| 16 bits| 0x0000
R1| 16 bits| 0x0000
R2| 16 bits| 0x0000
R3| 16 bits| 0x0000
R4| 16 bits| 0x0000
R5| 16 bits| 0x0000
R6| 16 bits| 0x0000
R7| 16 bits| 0x0000

2.1 Register Characteristics

- Each register stores 16 bits.
- Registers support unsigned and signed interpretations.
- All eight registers are readable.
- All eight registers are writable.
- Registers are used for arithmetic and logical operations.
- Registers can hold memory addresses.
- Registers can transfer data between one another.

2.2 Register Naming

Assembly programs will identify general-purpose registers using their names.

Examples:

MOV R1, 100
MOV R2, 200
ADD R3, R1, R2

3. Special-Purpose Registers

3.1 Program Counter (PC)

Width: 16 bits.

The Program Counter stores the address of the next instruction to be fetched.

Responsibilities:

- Track instruction addresses.
- Advance during sequential execution.
- Support jumps and branches.
- Support function calls and returns.
- Support processor reset.

3.2 Stack Pointer (SP)

Width: 16 bits.

The Stack Pointer identifies the current stack position.

Responsibilities:

- Manage stack operations.
- Support function calls.
- Support function returns.
- Store temporary execution data.
- Support interrupt handling in future versions.

The stack grows toward lower memory addresses.

3.3 Instruction Register (IR)

Width: 16 bits.

The Instruction Register holds the currently fetched instruction.

Responsibilities:

- Store machine instructions.
- Provide instruction data to the decoder.
- Preserve the current instruction during execution.

3.4 Status Register (FLAGS)

Width: 4 bits initially.

The status register contains four condition flags.

Flag| Name| Meaning
Z| Zero| Result equals zero
C| Carry| Arithmetic operation produced a carry or borrow condition as defined
N| Negative| Result has its most significant bit set
V| Overflow| Signed arithmetic overflow occurred

Each flag is one bit.

3.5 Memory Address Register (MAR)

Width: 16 bits.

Stores the memory address involved in a read or write operation.

3.6 Memory Data Register (MDR)

Width: 16 bits.

Temporarily stores data transferred between the CPU and memory.

4. Register Access Rules

Register| Read| Write
R0–R7| Yes| Yes
PC| Yes| Controlled
SP| Yes| Controlled
IR| Internal| Internal
FLAGS| Yes| Controlled
MAR| Internal| Internal
MDR| Internal| Internal

Controlled access means the register is modified through defined processor operations rather than unrestricted software access.

5. Register Reset Behavior

When REJ-16 receives a processor reset:

- R0–R7 are cleared to 0x0000.
- PC is loaded with the configured reset address.
- SP is loaded with the configured stack address.
- IR is cleared to 0x0000.
- FLAGS are cleared.
- MAR is cleared.
- MDR is cleared.

The reset address and stack address are defined by the memory architecture.

6. Register Data Representation

All general-purpose registers store 16-bit bit patterns.

Unsigned range:

0 to 65,535.

Signed two's-complement range:

-32,768 to 32,767.

The processor does not attach a permanent signed or unsigned type to a register.

Instructions determine how the stored bits are interpreted.

7. Register Operations

The processor must support:

1. Register reading.
2. Register writing.
3. Register-to-register transfers.
4. Immediate value loading.
5. ALU operand selection.
6. ALU result storage.
7. Program counter updates.
8. Stack pointer updates.
9. Status flag updates.
10. Register inspection during debugging.

8. Register and ALU Interaction

The general-purpose register bank supplies operands to the ALU.

The ALU performs the requested operation and returns its result.

The destination register receives the result when the instruction requires register write-back.

Example:

MOV R1, 15
MOV R2, 25
ADD R3, R1, R2

Expected result:

R3 = 40.

9. Register Validation

The processor must detect:

- Invalid register identifiers.
- Invalid register access.
- Values outside the 16-bit range when strict input validation is required.
- Invalid special-register operations.

Register values must remain within the range:

0x0000–0xFFFF.

Arithmetic results are reduced to their defined 16-bit representation, with status flags recording relevant conditions.

10. Future Register Extensions

Future architecture versions may introduce:

- Additional general-purpose registers.
- Register banking.
- Dedicated multiply/divide registers.
- Hardware performance counters.
- Expanded processor status flags.
- Floating-point registers.
- Vector registers.
- Privilege-control registers.

These additions will require a documented architecture revision.

11. Implementation Requirements

The software implementation must provide:

1. A centralized register bank.
2. Defined register identifiers.
3. Read and write operations.
4. Register reset functionality.
5. 16-bit value enforcement.
6. Special-register access rules.
7. Status flag management.
8. Register inspection for debugging.
9. Unit tests for register behavior.

---

REJ-16 — Designed from architecture to execution.