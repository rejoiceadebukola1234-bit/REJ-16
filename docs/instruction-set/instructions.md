REJ-16 Instruction Definitions

1. Introduction

This document defines the behavior of individual instructions supported by the REJ-16 processor.

Each instruction specifies:

- Mnemonic.
- Purpose.
- Operand requirements.
- Operation.
- Flag behavior.
- Execution rules.
- Error conditions.

The instructions described here form the initial planned instruction set. They become implemented only when supported by the assembler and processor simulator.

2. Data Transfer Instructions

MOV — Move Data

Purpose: Copy data from a source operand to a destination register.

Example:

MOV R1, R2

Operation:

R1 = R2

The source remains unchanged.

LOAD — Load from Memory

Purpose: Read data from memory into a register.

Example:

LOAD R1, [R2]

Operation:

R1 = MEMORY[R2]

STORE — Store to Memory

Purpose: Write register data into memory.

Example:

STORE [R2], R1

Operation:

MEMORY[R2] = R1

PUSH — Push to Stack

Purpose: Place a value on the stack.

The stack grows toward lower memory addresses.

POP — Pop from Stack

Purpose: Retrieve a value from the top of the stack.

The stack pointer is updated according to the stack convention.

3. Arithmetic Instructions

ADD — Addition

Example:

ADD R1, R2

Operation:

R1 = R1 + R2

Updates applicable status flags.

SUB — Subtraction

Example:

SUB R1, R2

Operation:

R1 = R1 - R2

Updates applicable status flags.

MUL — Multiplication

Example:

MUL R1, R2

Operation:

R1 = (R1 * R2) & 0xFFFF

The initial result is the lower 16 bits of the mathematical product.

DIV — Division

Example:

DIV R1, R2

Operation:

R1 = R1 / R2

The initial instruction uses unsigned integer division. The remainder behavior will be specified in the final ISA semantics.

Division by zero must raise a processor exception.

INC — Increment

Example:

INC R1

Operation:

R1 = R1 + 1

DEC — Decrement

Example:

DEC R1

Operation:

R1 = R1 - 1

4. Logical and Bitwise Instructions

AND — Bitwise AND

AND R1, R2

Operation:

R1 = R1 & R2

OR — Bitwise OR

OR R1, R2

Operation:

R1 = R1 | R2

XOR — Bitwise Exclusive OR

XOR R1, R2

Operation:

R1 = R1 ^ R2

NOT — Bitwise Complement

NOT R1

Operation:

R1 = ~R1 & 0xFFFF

SHL — Shift Left

SHL R1, 1

Operation:

R1 = (R1 << 1) & 0xFFFF

SHR — Logical Shift Right

SHR R1, 1

Operation:

R1 = R1 >> 1

Shift counts will be restricted to the range 0–15.

5. Comparison Instructions

CMP — Compare

Example:

CMP R1, R2

Conceptual operation:

TEMP = R1 - R2

CMP updates the status flags without changing either source register.

The exact carry, zero, negative and overflow behavior follows the ALU specification.

6. Control Flow Instructions

JMP — Unconditional Jump

JMP target

Transfers execution to the specified target address.

JZ — Jump if Zero

JZ target

Branches when:

Z = 1

JNZ — Jump if Not Zero

JNZ target

Branches when:

Z = 0

JC — Jump if Carry

JC target

Branches when:

C = 1

JNC — Jump if No Carry

JNC target

Branches when:

C = 0

CALL — Call Subroutine

CALL function

Saves the return address and transfers execution to the target.

RET — Return from Subroutine

RET

Restores the saved return address and resumes execution.

7. Processor Control Instructions

NOP — No Operation

NOP

Performs no architectural operation other than normal instruction progression.

HALT — Stop Execution

HALT

Places the processor into its halted state.

Execution resumes only through a defined reset or future supported interrupt mechanism.

8. Instruction Behavior Requirements

Every implemented instruction must:

1. Validate its operands.
2. Follow its documented operation.
3. Respect the 16-bit register width.
4. Update flags only when specified.
5. Handle memory access correctly.
6. Respect instruction boundaries.
7. Produce consistent results in the simulator.

9. Error Conditions

The processor must eventually define behavior for:

- Invalid opcodes.
- Invalid register identifiers.
- Division by zero.
- Invalid memory addresses.
- Invalid instruction operands.
- Stack boundary violations.
- Invalid branch targets.

10. Implementation Status

All instructions in this document are part of the planned initial ISA.

Their exact binary encoding, operand layouts, instruction lengths and complete flag semantics will be finalized in the opcode and addressing-mode specifications before implementation.