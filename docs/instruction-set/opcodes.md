REJ-16 Opcode Specification

1. Introduction

An opcode is the binary identifier that tells the processor which instruction to execute.

The REJ-16 opcode specification defines how instructions are represented in machine code.

This document establishes the initial opcode allocation and encoding principles.

2. Instruction Encoding Design

REJ-16 uses a 16-bit instruction register.

However, instructions may require additional information, such as:

- Source registers.
- Destination registers.
- Immediate values.
- Memory addresses.
- Branch destinations.

Therefore, REJ-16 will use a variable-length instruction format.

An instruction consists of:

- One primary 16-bit instruction word.
- Zero or more extension words when required.

Each extension word is 16 bits.

The Program Counter advances according to the total length of the instruction.

3. Primary Instruction Word

The initial primary instruction word uses this layout:

Bits| Width| Purpose
15–12| 4 bits| Opcode
11–9| 3 bits| Destination register
8–6| 3 bits| Source register
5–4| 2 bits| Addressing mode
3–0| 4 bits| Instruction-specific information

This format supports eight general-purpose registers because three bits can identify R0–R7.

The primary word alone cannot represent every possible operand combination. Extension words will provide additional information.

4. Opcode Allocation

The initial opcode allocation is:

Opcode| Hex| Instruction| Category
0000| 0x0| NOP| Control
0001| 0x1| MOV| Data transfer
0010| 0x2| LOAD| Data transfer
0011| 0x3| STORE| Data transfer
0100| 0x4| ADD| Arithmetic
0101| 0x5| SUB| Arithmetic
0110| 0x6| MUL| Arithmetic
0111| 0x7| DIV| Arithmetic
1000| 0x8| AND| Logical
1001| 0x9| OR| Logical
1010| 0xA| XOR| Logical
1011| 0xB| NOT| Logical
1100| 0xC| CMP| Comparison
1101| 0xD| JMP| Control flow
1110| 0xE| Conditional branch family| Control flow
1111| 0xF| Extended instruction family| Extended

This is a provisional allocation. The extended instruction family will provide room for instructions that cannot fit into the primary opcode space.

5. Instruction-Specific Suboperations

The final four bits may identify suboperations within an opcode family.

For example, the conditional branch family may reserve suboperation values for:

Suboperation| Instruction
0000| JZ
0001| JNZ
0010| JC
0011| JNC

The extended instruction family may reserve suboperations for:

Suboperation| Instruction
0000| PUSH
0001| POP
0010| INC
0011| DEC
0100| SHL
0101| SHR
0110| CALL
0111| RET
1000| HALT

The exact allocation must be checked against the complete instruction format before implementation.

6. Extension Words

Extension words provide information that does not fit in the primary instruction word.

They may contain:

- 16-bit immediate values.
- 16-bit memory addresses.
- 16-bit branch destinations.
- Additional instruction operands.

For example, a future instruction might use:

Primary word: opcode and register information
Extension word: 16-bit immediate value

The assembler must calculate the complete instruction length and encode extension words in the correct order.

7. Opcode Decoding

The CPU decoder will:

1. Read the primary instruction word.
2. Extract the opcode.
3. Identify the instruction family.
4. Decode the destination and source register fields.
5. Interpret the addressing and instruction-specific fields.
6. Determine whether extension words are required.
7. Retrieve any required extension words.
8. Execute the instruction.

8. Reserved Opcodes

Opcode and suboperation combinations not assigned to a valid instruction are reserved.

Executing an invalid or reserved encoding must produce a defined invalid-instruction exception.

Reserved combinations must not be silently interpreted as unrelated instructions.

9. Encoding Compatibility

The following components must follow the same opcode specification:

- Assembler.
- Instruction decoder.
- CPU simulator.
- Debugger.
- Future Verilog processor implementation.

Any change to an opcode allocation must be documented and reflected in every affected component.

10. Design Status

The opcode allocation in this document is provisional.

Before implementation, every instruction must have a complete and unambiguous encoding, including:

- Opcode.
- Suboperation where applicable.
- Register fields.
- Addressing mode.
- Immediate or address extension words.
- Total instruction length.

No assembler or decoder implementation should assume that this provisional table is the final machine-code specification.