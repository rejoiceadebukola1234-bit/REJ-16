REJ-16 CPU Architecture

Project: REJ-16
Document: CPU Architecture Specification
Version: 1.0
Status: Initial Design

---

1. Introduction

The REJ-16 CPU is the central processing component responsible for fetching, decoding and executing machine instructions.

It coordinates arithmetic operations, logical operations, memory access, register transfers, branching and processor control.

The CPU is designed as a modular architecture consisting of independent functional units.

2. CPU Architecture Overview

The REJ-16 CPU consists of the following major units:

1. Control Unit.
2. Arithmetic Logic Unit.
3. General-Purpose Register Bank.
4. Special-Purpose Registers.
5. Instruction Decoder.
6. Instruction Register.
7. Program Counter.
8. Memory Interface Unit.
9. Internal Data Path.
10. Execution Unit.
11. Status and Flag Unit.

Each unit has a defined responsibility and communicates with other units through internal data paths and control signals.

3. CPU Data Width

The initial processor uses the following specifications:

Specification| Width
CPU word size| 16 bits
Internal data path| 16 bits
Data bus| 16 bits
Address bus| 16 bits
General-purpose registers| 16 bits
ALU result| 16 bits
Instruction Register| 16 bits

4. General-Purpose Register Bank

The processor contains eight general-purpose registers.

Register| Description
R0| General-purpose register
R1| General-purpose register
R2| General-purpose register
R3| General-purpose register
R4| General-purpose register
R5| General-purpose register
R6| General-purpose register
R7| General-purpose register

Each register stores a 16-bit unsigned bit pattern. Signed interpretation is determined by the instruction being executed.

All general-purpose registers are writable in the initial architecture.

5. Special-Purpose Registers

5.1 Program Counter (PC)

Stores the address of the next instruction to fetch.

Width: 16 bits.

5.2 Instruction Register (IR)

Stores the currently fetched 16-bit instruction.

Width: 16 bits.

5.3 Stack Pointer (SP)

Stores the address of the current stack position.

Width: 16 bits.

5.4 Status Register (FLAGS)

Stores processor condition flags.

Initial flags:

- Z: Zero.
- C: Carry.
- N: Negative.
- V: Overflow.

5.5 Memory Address Register (MAR)

Stores the address involved in a memory operation.

Width: 16 bits.

5.6 Memory Data Register (MDR)

Temporarily stores data transferred between the CPU and memory.

Width: 16 bits.

6. Arithmetic Logic Unit

The ALU performs:

Arithmetic Operations

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Increment.
- Decrement.
- Modulo.
- Negation.

Logical Operations

- AND.
- OR.
- XOR.
- NOT.
- NAND.
- NOR.

Bit Operations

- Logical shift left.
- Logical shift right.
- Arithmetic shift right.
- Rotate left.
- Rotate right.

All arithmetic results are initially represented using 16-bit values. Carry and overflow information are maintained separately.

7. Control Unit

The control unit coordinates the operation of the processor.

Its responsibilities include:

1. Managing instruction execution.
2. Selecting ALU operations.
3. Controlling register access.
4. Managing memory reads.
5. Managing memory writes.
6. Controlling instruction sequencing.
7. Managing branching.
8. Handling processor states.
9. Managing exceptions.

8. Instruction Decoder

The instruction decoder interprets the instruction stored in the Instruction Register.

It identifies:

- Operation code.
- Destination register.
- Source register.
- Operand information.
- Addressing mode.
- Immediate values where applicable.

The instruction decoder uses the official REJ-16 instruction encoding specification.

9. Memory Interface Unit

The memory interface manages communication between the CPU and unified memory.

Responsibilities include:

- Instruction fetching.
- Memory reads.
- Memory writes.
- Address generation.
- Data transfers.
- Memory boundary validation.

The memory system uses 16-bit byte addresses and a 16-bit data interface.

10. Internal Data Path

The internal data path transfers information between the register bank, ALU, control unit and memory interface.

The primary data path supports:

1. Register-to-register transfers.
2. Register-to-ALU transfers.
3. ALU-to-register transfers.
4. Memory-to-register transfers.
5. Register-to-memory transfers.
6. Program counter updates.

The software implementation will model these transfers explicitly where needed.

11. Execution Unit

The execution unit coordinates decoded instructions.

Its responsibilities include:

- Arithmetic execution.
- Logical execution.
- Data movement.
- Branch execution.
- Memory operations.
- Stack operations.
- Processor control instructions.

12. CPU Execution States

The initial CPU supports:

State| Function
RESET| Initialize processor state
FETCH| Retrieve instruction
DECODE| Interpret instruction
EXECUTE| Perform instruction
WRITEBACK| Store execution results
HALTED| Stop normal execution
EXCEPTION| Handle execution faults

13. Reset Behavior

When the processor is reset:

1. General-purpose registers are initialized to zero.
2. The status register is cleared.
3. The Instruction Register is cleared.
4. The Program Counter is initialized to the configured reset address.
5. The Stack Pointer is initialized to the configured stack location.
6. The processor enters its initial execution state.

Memory initialization follows the memory subsystem specification.

14. CPU Architecture Extensions

Future versions may introduce:

- Instruction pipelines.
- Cache memory.
- Additional registers.
- Multiple execution units.
- Hardware interrupt support.
- Advanced branch handling.
- Hardware performance counters.
- FPGA-specific optimizations.

15. Design Requirements

The CPU implementation must:

1. Follow the official REJ-16 architecture.
2. Maintain 16-bit register values.
3. Enforce the defined address range.
4. Execute only valid instructions.
5. Maintain consistent processor state.
6. Update flags according to instruction specifications.
7. Handle invalid operations predictably.
8. Support deterministic instruction execution.

---

REJ-16 — Designed from architecture to execution.