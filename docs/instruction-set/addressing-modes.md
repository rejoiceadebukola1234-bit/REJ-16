REJ-16 Addressing Modes

1. Introduction

Addressing modes define how an instruction locates the data it needs to operate on.

The REJ-16 processor will support multiple addressing modes to provide flexibility when working with registers, memory and constants.

2. Register Addressing

Register addressing uses a general-purpose register as an operand.

Example:

MOV R1, R2
ADD R1, R3

Explanation:

- R1 is the destination register.
- R2 or R3 is the source register.
- Each register stores 16 bits.

This addressing mode avoids additional data-memory access.

3. Immediate Addressing

Immediate addressing places a constant value in the instruction stream.

Example:

MOV R1, #25
ADD R1, #10

The "#" symbol identifies an immediate value in assembly syntax.

A 16-bit immediate value will be stored in an extension word when required.

The assembler must validate that the immediate value fits the permitted range for the instruction.

4. Direct Addressing

Direct addressing specifies the memory address containing the operand.

Example:

LOAD R1, [0x2000]
STORE [0x2000], R1

Explanation:

- The address identifies a memory location.
- LOAD reads from that location.
- STORE writes to that location.

The initial address width is 16 bits.

5. Register-Indirect Addressing

Register-indirect addressing uses a register to hold the memory address.

Example:

LOAD R1, [R2]
STORE [R2], R1

Explanation:

- R2 contains the memory address.
- The processor accesses the memory location identified by R2.

This mode is useful for pointers and accessing data structures.

6. Relative Addressing

Relative addressing calculates a destination using an offset relative to the Program Counter.

Conceptual formula:

TARGET = PC_AFTER_INSTRUCTION + SIGNED_OFFSET

Example:

JMP relative_target

The offset may be represented using a signed 16-bit extension word in the initial design.

The exact base address and offset interpretation must be identical in the assembler and CPU simulator.

7. Memory Access Width

REJ-16 will support:

- 8-bit memory reads.
- 16-bit memory reads.
- 8-bit memory writes.
- 16-bit memory writes.

The initial memory architecture uses little-endian byte ordering.

For a 16-bit value:

- The lower byte occupies the lower address.
- The upper byte occupies the next address.

Memory-access instructions must define their access width explicitly or use a documented default.

8. Address Validation

The processor and simulator must validate memory accesses.

The initial address space contains 65,536 bytes.

Valid byte addresses range from:

0x0000 to 0xFFFF

A 16-bit access must also ensure that both bytes are inside the valid address space.

Invalid accesses must produce a defined memory-access exception.

9. Addressing Mode Selection

The primary instruction format reserves two bits for addressing-mode selection.

The provisional encoding is:

Bits| Addressing Mode
00| Register
01| Immediate
10| Direct
11| Register-indirect

Relative addressing will be handled through the appropriate control-flow instruction format.

The final instruction encoding must ensure that these fields do not conflict with instruction-specific suboperations.

10. Assembler Responsibilities

The assembler must:

1. Recognize addressing syntax.
2. Identify registers.
3. Parse immediate values.
4. Resolve memory addresses.
5. Resolve relative labels.
6. Validate operand combinations.
7. Generate the required extension words.
8. Calculate the correct instruction length.

11. Simulator Responsibilities

The CPU simulator must:

1. Decode the selected addressing mode.
2. Retrieve the correct operand.
3. Perform memory access when required.
4. Apply the instruction operation.
5. Preserve the documented register and flag behavior.

12. Future Extensions

Possible future addressing modes include:

- Base-plus-offset addressing.
- Indexed addressing.
- Stack-relative addressing.
- Indirect memory addressing.
- Scaled-index addressing.

These modes may be introduced through a documented ISA extension.

13. Design Status

This document establishes the initial addressing-mode design.

The final binary representation, operand-size rules and instruction-specific restrictions must be resolved before assembler and CPU implementation.