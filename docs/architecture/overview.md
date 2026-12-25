REJ-16 Architecture Overview

Document: Architecture Overview
Architecture: REJ-16
Version: 1.0
Status: Initial Design

---

1. Introduction

REJ-16 is a custom 16-bit microprocessor architecture designed to execute machine instructions, process data and coordinate computer operations.

The processor will initially be implemented as a software-based architecture using Python.

The architecture will be designed independently, with a defined instruction set, register organization, memory model and execution system.

The design will also support future hardware implementation using Verilog.

2. Architecture Design Goals

The REJ-16 architecture is designed around the following goals:

1. Simple and understandable processor organization.
2. Efficient instruction execution.
3. Modular hardware-oriented design.
4. Consistent instruction encoding.
5. Flexible memory addressing.
6. Expandable instruction set.
7. Reliable exception handling.
8. Easy software simulation.
9. Future FPGA compatibility.
10. Clear separation between processor components.

3. Processor Organization

The REJ-16 processor consists of the following major components:

3.1 Arithmetic Logic Unit (ALU)

The ALU performs arithmetic, logical and bitwise operations.

3.2 Register Bank

The register bank contains eight general-purpose 16-bit registers.

The initial register names are:

- R0
- R1
- R2
- R3
- R4
- R5
- R6
- R7

Special-purpose registers will be defined separately.

3.3 Control Unit

The control unit coordinates processor activities and determines how instructions are executed.

3.4 Instruction Decoder

The instruction decoder interprets machine instructions and identifies their operations and operands.

3.5 Program Counter

The Program Counter (PC) stores the address of the next instruction to fetch.

3.6 Memory Interface

The memory interface manages communication between the processor and memory.

3.7 Execution Unit

The execution unit coordinates the execution of decoded instructions.

4. Architectural Data Widths

The initial architecture uses the following widths:

Component| Width
Processor word| 16 bits
General-purpose registers| 16 bits
ALU operands| 16 bits
ALU result| 16 bits
Data bus| 16 bits
Address bus| 16 bits
Program Counter| 16 bits
Instruction Register| 16 bits

A 16-bit address bus supports 65,536 byte-addressable memory locations.

The architectural address range is 0x0000–0xFFFF.

5. Memory Architecture

The initial REJ-16 software implementation will use a unified memory model.

Program instructions and data will share the same address space.

Memory will support:

- Byte addressing.
- 8-bit memory reads.
- 8-bit memory writes.
- 16-bit memory reads.
- 16-bit memory writes.
- Instruction fetching.
- Data loading.
- Data storage.
- Stack operations.

All multi-byte memory operations will use a defined byte ordering. The initial design will use little-endian ordering.

6. Instruction Execution Model

REJ-16 will initially use a sequential Fetch–Decode–Execute architecture.

Fetch

The processor reads an instruction from the memory address stored in the Program Counter.

Decode

The instruction decoder identifies the operation and extracts the required operands.

Execute

The execution unit performs the requested operation.

Write Back

When necessary, the result is written to a destination register or memory location.

Update

The processor updates its status flags and prepares the next instruction address.

7. Processor Communication

The processor components communicate through internal data values, control signals and memory operations.

The ALU receives operands from the register system.

The control unit determines the required operation.

The decoder interprets the current instruction.

The execution unit coordinates the operation.

The memory interface handles memory access.

8. Processor Operating States

The initial processor simulator will support these states:

State| Description
RESET| Processor initialization
FETCH| Fetching an instruction
DECODE| Decoding an instruction
EXECUTE| Executing an instruction
HALTED| Processor execution stopped
EXCEPTION| An execution error occurred

9. Architecture Extensibility

Future architecture extensions may include:

- Instruction pipelining.
- Cache memory.
- Hardware interrupts.
- Memory protection.
- Multiple execution units.
- Additional registers.
- Hardware timers.
- Input/output peripherals.
- Advanced processor debugging.
- FPGA implementation.

These extensions must preserve the consistency of the core architecture.

10. Design Constraints

The initial architecture will follow these constraints:

1. General-purpose registers are 16 bits wide.
2. The initial general-purpose register count is eight.
3. The address space is 16 bits.
4. Instructions must have explicitly defined binary encodings.
5. Arithmetic results must follow defined 16-bit behavior.
6. Memory access must remain within the architectural address range.
7. Undefined instructions must generate an invalid-instruction exception.
8. All processor state changes must be reproducible in the simulator.

11. Conclusion

The REJ-16 architecture provides the foundation for developing an independent microprocessor system.

Every future component must follow the architectural rules defined in this document.

The architecture will evolve through documented versions as new capabilities are implemented and tested.

---

REJ-16 — Designed from architecture to execution.