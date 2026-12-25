REJ-16 Instruction Encoding and Opcode Specification

1. Purpose

This document defines the binary encoding of REJ-16 instructions.

The instruction encoding determines how assembly instructions are represented in memory and how the instruction decoder interprets them.

The design uses 16-bit instruction words, a 4-bit primary opcode, family-specific instruction formats, and optional extension words.

2. Fundamental Encoding Rules

- Every instruction word is 16 bits.
- The primary opcode occupies bits 15–12.
- The remaining 12 bits are interpreted according to the instruction family.
- Some instructions contain additional 16-bit extension words.
- All instruction words and extension words occupy two bytes.
- The program counter stores byte addresses.
- Instructions and extension words are stored in little-endian byte order.
- Reserved bits must be zero in version 1.

3. Primary Opcode Allocation

Primary opcode| Family| Purpose
0000| SYSTEM| NOP, HALT, RET
0001| MOV| Register-to-register transfer
0010| MOVI| Immediate-to-register transfer
0011| ALU| Arithmetic and binary logic
0100| UNARY| Single-register operations
0101| LOAD| Read memory into a register
0110| STORE| Write a register to memory
0111| BRANCH| Conditional and unconditional branches
1000| Reserved| Future expansion
1001| STACK| PUSH and POP
1010–1111| Reserved| Future instruction families

These assignments are part of REJ-16 ISA version 1.

4. Register Encoding

General-purpose registers use three-bit identifiers.

Register| Binary
R0| 000
R1| 001
R2| 010
R3| 011
R4| 100
R5| 101
R6| 110
R7| 111

Special registers are not directly encoded as general-purpose register operands in version 1.

5. SYSTEM Format

Primary opcode: "0000"

Bits| Field
15–12| Primary opcode
11–8| System operation
7–0| Reserved

System operations:

Subopcode| Instruction
0000| NOP
0001| HALT
0010| RET

All reserved bits must be zero.

6. MOV Format

Primary opcode: "0001"

Used for transferring data between general-purpose registers.

Bits| Field
15–12| Primary opcode
11–9| Destination register
8–6| Source register
5–0| Reserved

Example:

"MOV R1, R2"

Copies the value in R2 into R1.

This instruction occupies one word.

7. MOVI Format

Primary opcode: "0010"

Used for loading a 16-bit immediate value into a register.

First word:

Bits| Field
15–12| Primary opcode
11–9| Destination register
8–0| Reserved

Second word:

- Contains the complete 16-bit immediate value.

Example:

"MOV R1, #500"

The assembler emits the MOVI instruction word followed by an extension word containing 500.

This instruction occupies two words.

8. ALU Format

Primary opcode: "0011"

Used for arithmetic, comparison, and binary logical operations.

Bits| Field
15–12| Primary opcode
11–8| ALU subopcode
7–5| Destination register
4–2| Source register
1–0| Reserved

ALU suboperations:

Subopcode| Instruction
0000| ADD
0001| SUB
0010| MUL
0011| DIV
0100| AND
0101| OR
0110| XOR
0111| CMP

Examples:

"ADD R1, R2"

"SUB R3, R4"

"CMP R1, R2"

For CMP, the destination field identifies the left operand. The comparison updates flags without modifying that register.

All ALU instructions occupy one word.

9. UNARY Format

Primary opcode: "0100"

Used for operations involving one register.

Bits| Field
15–12| Primary opcode
11–8| Operation
7–5| Register
4–0| Operation-specific parameter

Operations:

Subopcode| Instruction| Parameter
0000| INC| Must be zero
0001| DEC| Must be zero
0010| NOT| Must be zero
0011| SHL| Shift count
0100| SHR| Shift count

For INC, DEC, and NOT, all five parameter bits must be zero.

For SHL and SHR, the parameter contains the shift count from 0 to 31.

These instructions occupy one word.

10. LOAD Format

Primary opcode: "0101"

LOAD transfers a 16-bit value from memory into a general-purpose register.

Two addressing forms are supported.

Register-indirect

Bits| Field
15–12| Primary opcode
11–9| Destination register
8–7| Addressing mode: 00
6–4| Base register
3–0| Reserved

Example:

"LOAD R1, [R2]"

Loads the 16-bit value from the memory address stored in R2 into R1.

Absolute addressing

Bits| Field
15–12| Primary opcode
11–9| Destination register
8–7| Addressing mode: 01
6–0| Reserved

The following extension word contains the 16-bit memory address.

Example:

"LOAD R1, [0x8000]"

This instruction occupies two words.

Addressing modes "10" and "11" are reserved.

11. STORE Format

Primary opcode: "0110"

STORE transfers a 16-bit value from a general-purpose register into memory.

Register-indirect

Bits| Field
15–12| Primary opcode
11–9| Source register
8–7| Addressing mode: 00
6–4| Base register
3–0| Reserved

Example:

"STORE [R2], R1"

Stores the value in R1 at the memory address contained in R2.

Absolute addressing

Bits| Field
15–12| Primary opcode
11–9| Source register
8–7| Addressing mode: 01
6–0| Reserved

The following extension word contains the 16-bit destination address.

Example:

"STORE [0x8000], R1"

This instruction occupies two words.

Addressing modes "10" and "11" are reserved.

12. BRANCH Format

Primary opcode: "0111"

Used for changing the program counter based on a condition.

Bits| Field
15–12| Primary opcode
11–8| Branch operation
7–0| Reserved

The next word contains a signed 16-bit byte displacement.

The displacement is relative to the address immediately after the complete instruction.

Target calculation:

"Target = PC_after_instruction + signed_displacement"

The displacement must be even because instruction addresses are word-aligned.

Branch operations:

Subopcode| Instruction
0000| JMP
0001| JZ
0010| JNZ
0011| JC
0100| JNC
0101| CALL

Examples:

"JMP LOOP"

"JZ FINISH"

"JNZ REPEAT"

"CALL FUNCTION"

The assembler calculates the displacement from the address following the extension word.

CALL pushes the return address, which is the address immediately after its extension word, onto the stack before changing the PC.

All branch instructions occupy two words.

13. STACK Format

Primary opcode: "1001"

Bits| Field
15–12| Primary opcode
11–8| Stack operation
7–5| Register
4–0| Reserved

Stack operations:

Subopcode| Instruction
0000| PUSH
0001| POP

Examples:

"PUSH R1"

"POP R2"

PUSH stores the selected 16-bit register value on the stack.

POP retrieves a 16-bit value from the stack into the selected register.

These instructions occupy one word.

14. Instruction Lengths

Instruction family| Length
SYSTEM| 1 word
MOV| 1 word
MOVI| 2 words
ALU| 1 word
UNARY| 1 word
LOAD register-indirect| 1 word
LOAD absolute| 2 words
STORE register-indirect| 1 word
STORE absolute| 2 words
BRANCH| 2 words
STACK| 1 word

Each word occupies two bytes.

The processor must fetch all extension words before executing an instruction.

The PC must ultimately point to the first byte after the complete instruction unless execution changes the control flow.

15. Reserved Encodings

Reserved primary opcodes and subopcodes must not silently execute as valid instructions.

The decoder must identify unsupported encodings and report an illegal-instruction exception.

Reserved fields must contain zero.

16. Version 1 Instruction Scope

The initial implementation will support:

- NOP and HALT
- MOV and MOVI
- ADD, SUB, MUL, DIV
- AND, OR, XOR, NOT
- CMP
- INC and DEC
- SHL and SHR
- LOAD and STORE
- JMP, JZ, JNZ, JC, JNC
- CALL and RET
- PUSH and POP

Byte-oriented memory instructions, additional addressing modes, and more advanced instruction families are reserved for future versions.

17. Compatibility and Versioning

This encoding defines REJ-16 ISA version 1.

Once the assembler and simulator are implemented, the encoding must be validated with automated tests.

Any later change that alters the meaning or binary layout of an existing instruction must be documented as an ISA compatibility change.