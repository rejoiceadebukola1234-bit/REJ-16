REJ-16 Arithmetic Logic Unit (ALU)

Project: REJ-16
Document: ALU Architecture Specification
Version: 1.0
Status: Initial Design

---

1. Introduction

The Arithmetic Logic Unit (ALU) is a fundamental component of the REJ-16 processor.

It performs arithmetic, logical, comparison and bit-manipulation operations on 16-bit operands.

The ALU receives operands from the register bank or immediate values and returns results to the execution unit.

The ALU also generates condition information used to update the processor status flags.

2. ALU Architecture

The initial REJ-16 ALU uses:

- 16-bit input operands.
- 16-bit primary result.
- Four condition flags.
- Operation selection through ALU control signals.
- Defined arithmetic overflow behavior.
- Deterministic operation results.

The ALU is designed as an independent module.

3. Arithmetic Operations

The ALU must support the following operations:

Operation| Description
ADD| Addition
SUB| Subtraction
MUL| Multiplication
DIV| Unsigned division
SDIV| Signed division
MOD| Unsigned remainder
SMOD| Signed remainder
INC| Increment
DEC| Decrement
NEG| Two's-complement negation

3.1 Addition

Adds two 16-bit operands.

Example:

A = 100
B = 50

Result = 150.

3.2 Subtraction

Subtracts the second operand from the first.

Example:

A = 100
B = 30

Result = 70.

3.3 Multiplication

Multiplies two 16-bit operands.

The mathematical product is calculated using sufficient intermediate precision.

The primary result contains the lower 16 bits.

The architecture may expose the upper 16 bits through an extended-result mechanism in a future instruction extension.

3.4 Division

Performs unsigned integer division.

The quotient is returned as the primary result.

Division by zero generates a defined processor exception.

3.5 Signed Arithmetic

Signed arithmetic uses 16-bit two's-complement representation.

Signed division truncates toward zero.

The exceptional case of dividing -32768 by -1 must be detected as signed overflow.

4. Logical Operations

The ALU supports:

Operation| Description
AND| Bitwise AND
OR| Bitwise OR
XOR| Bitwise exclusive OR
NOT| Bitwise inversion
NAND| NOT AND
NOR| NOT OR

All logical operations produce 16-bit results.

5. Bit Manipulation Operations

The ALU supports:

1. Logical shift left.
2. Logical shift right.
3. Arithmetic shift right.
4. Rotate left.
5. Rotate right.
6. Bitwise inversion.
7. Bit testing.
8. Bit setting.
9. Bit clearing.

Shift and rotation counts must be validated and interpreted according to the instruction specification.

For the initial architecture, shift counts are restricted to 0–15.

6. Comparison Operations

The ALU must support:

- Equal comparison.
- Not-equal comparison.
- Unsigned greater-than comparison.
- Unsigned less-than comparison.
- Signed greater-than comparison.
- Signed less-than comparison.
- Greater-than-or-equal comparison.
- Less-than-or-equal comparison.

Comparison operations update the appropriate condition flags.

The comparison result may also be used by conditional branch instructions.

7. Status Flags

The initial REJ-16 ALU uses four flags.

7.1 Zero Flag (Z)

Set when the 16-bit result equals zero.

7.2 Carry Flag (C)

For addition, set when an unsigned carry occurs beyond bit 15.

For subtraction, set when no unsigned borrow occurs.

7.3 Negative Flag (N)

Set when bit 15 of the 16-bit result is one.

7.4 Overflow Flag (V)

Set when signed arithmetic produces a result outside the signed 16-bit range.

Logical and comparison operations follow their individually defined flag-update rules.

8. Arithmetic Precision

All primary ALU results are represented as 16-bit values.

The mathematical result may require more than 16 bits.

The ALU must preserve sufficient intermediate information to calculate carry and overflow correctly.

For example:

65535 + 1

The 16-bit result is 0x0000, with the carry flag set.

9. ALU Control Interface

The ALU receives:

- Operand A.
- Operand B.
- Operation selector.
- Optional shift count.
- Execution control information.

The ALU returns:

- Primary result.
- Carry information.
- Overflow information.
- Zero information.
- Negative information.
- Error status where applicable.

The control unit determines which ALU operation is selected.

10. Error Handling

The ALU must detect:

1. Division by zero.
2. Signed division overflow.
3. Invalid operation selectors.
4. Invalid shift counts.
5. Invalid operand formats.

Errors must be reported to the processor execution system.

The ALU must not silently produce undefined results.

11. ALU Testing Requirements

The ALU implementation must include tests for:

- Addition without overflow.
- Addition with carry.
- Subtraction.
- Subtraction with borrow.
- Signed arithmetic.
- Multiplication.
- Division.
- Division by zero.
- Logical operations.
- Shift operations.
- Rotation operations.
- Comparison operations.
- Zero flag.
- Negative flag.
- Carry flag.
- Overflow flag.
- Boundary values.

12. Future ALU Extensions

Future versions may support:

- 32-bit multiplication results.
- Dedicated multiply-accumulate operations.
- Floating-point operations.
- Bit-field extraction.
- Population count.
- Leading-zero count.
- Advanced arithmetic instructions.
- Vector operations.

13. Implementation Requirements

The software ALU must:

1. Operate on 16-bit operands.
2. Return deterministic results.
3. Implement all specified operations.
4. Correctly calculate condition flags.
5. Handle signed and unsigned operations.
6. Detect arithmetic exceptions.
7. Support independent unit testing.
8. Integrate with the register bank and execution unit.

---

REJ-16 — Designed from architecture to execution.