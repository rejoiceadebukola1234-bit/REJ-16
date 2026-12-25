REJ-16 Stack Architecture

1. Introduction

The stack is a memory structure used by the REJ-16 processor to store temporary data and manage function calls.

It follows the Last-In, First-Out (LIFO) principle.

The most recently stored value is the first value retrieved.

The stack is located inside the dedicated stack region defined by the REJ-16 memory map.

2. Stack Specifications

Property| Specification
Stack region| 0xF000–0xFEFF
Stack direction| Downward
Stack pointer| SP
Stack pointer width| 16 bits
Initial SP| 0xFF00
Data width| 16 bits
Byte ordering| Little-endian
Organization| LIFO

3. Stack Pointer

The Stack Pointer (SP) identifies the next available stack position according to the REJ-16 stack convention.

SP is a 16-bit special-purpose register.

It is used by:

- PUSH.
- POP.
- CALL.
- RET.
- Future interrupt-handling operations.

4. Stack Growth Direction

The REJ-16 stack grows toward lower memory addresses.

This means that each new stack value is stored at a lower address than the previous value.

The stack must remain within:

Lower boundary: 0xF000
Upper boundary: 0xFEFF

The initial SP value is:

SP = 0xFF00

5. PUSH Operation

PUSH places a 16-bit value onto the stack.

Example:

PUSH R1

Conceptual operation:

SP = SP - 2
MEMORY[SP] = R1

The value is stored using little-endian byte ordering.

The processor must check for stack overflow before completing the operation.

6. POP Operation

POP retrieves the 16-bit value at the top of the stack.

Example:

POP R1

Conceptual operation:

R1 = MEMORY[SP]
SP = SP + 2

The processor must check that the stack contains a valid value before completing the operation.

7. CALL Operation

CALL transfers execution to a subroutine.

Example:

CALL calculate

The processor must:

1. Calculate the return address.
2. Save the return address on the stack.
3. Transfer execution to the subroutine.

The return address must point to the instruction following the complete CALL instruction, including any extension words.

8. RET Operation

RET returns execution from a subroutine.

Example:

RET

The processor must:

1. Retrieve the saved return address.
2. Restore the Stack Pointer.
3. Load the return address into the Program Counter.
4. Continue execution.

RET must validate that a return address is available.

9. Stack Frame Concept

A stack frame is a region of stack storage associated with a function call.

Future REJ-16 software conventions may use stack frames for:

- Function parameters.
- Local variables.
- Saved registers.
- Return addresses.
- Temporary values.

The initial processor does not require a dedicated frame-pointer register.

A compiler or software convention may introduce one later.

10. Stack Safety

The processor simulator must detect:

Stack Overflow

Occurs when a push or call would move the stack beyond its permitted lower boundary.

Stack Underflow

Occurs when a pop or return attempts to retrieve data when no valid stack value is available.

Invalid Stack Access

Occurs when an operation accesses an address outside the permitted stack region.

These conditions must produce defined processor exceptions.

11. Stack Alignment

The initial REJ-16 stack uses 16-bit values.

Therefore, normal stack operations change SP in increments of two bytes.

The implementation should preserve word alignment for normal 16-bit stack operations.

12. Stack Testing Requirements

The simulator must eventually test:

1. Pushing one value.
2. Pushing multiple values.
3. Popping one value.
4. Popping multiple values.
5. Preserving LIFO order.
6. CALL and RET behavior.
7. Stack overflow detection.
8. Stack underflow detection.
9. Stack pointer restoration.
10. Correct little-endian storage.

13. Future Extensions

Possible extensions include:

- Interrupt stack frames.
- Automatic register preservation.
- Nested function calls.
- Stack tracing.
- Stack inspection in the debugger.
- Compiler-generated stack frames.

14. Design Status

This document defines the initial REJ-16 stack architecture.

The exact exception behavior and interaction with the Control Unit will be finalized in the processor's exception and interrupt specification.