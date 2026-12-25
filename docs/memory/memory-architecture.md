REJ-16 Memory Architecture

1. Introduction

The REJ-16 memory architecture defines how the processor accesses instructions, program data, stack data and other information.

The initial REJ-16 design uses a unified memory architecture based on the Von Neumann model.

This means instructions and data share the same memory address space.

2. Memory Specifications

Property| Specification
Architecture| Unified memory
Address width| 16 bits
Addressable memory| 65,536 bytes
Total capacity| 64 KiB
Data width| 16 bits
Minimum access width| 8 bits
Maximum initial access width| 16 bits
Byte ordering| Little-endian
Address range| 0x0000–0xFFFF

3. Unified Memory Architecture

The processor uses one memory space for:

- Program instructions.
- Program data.
- Stack data.
- Variables.
- Constants.
- Reserved system regions.

The same memory system is accessed during instruction fetching and data operations.

The Control Unit coordinates these accesses.

4. Memory Access Operations

The initial memory system supports four basic operations:

4.1 Read Byte

Reads one 8-bit value from a specified memory address.

Conceptual operation:

VALUE = MEMORY[ADDRESS]

4.2 Write Byte

Writes one 8-bit value to a specified memory address.

MEMORY[ADDRESS] = VALUE

4.3 Read Word

Reads a 16-bit value from two consecutive memory addresses.

With little-endian ordering:

VALUE = MEMORY[ADDRESS]
      | (MEMORY[ADDRESS + 1] << 8)

4.4 Write Word

Writes a 16-bit value into two consecutive memory addresses.

MEMORY[ADDRESS] = VALUE & 0xFF
MEMORY[ADDRESS + 1] = (VALUE >> 8) & 0xFF

A 16-bit access must not cross the end of the valid address space.

5. Little-Endian Byte Ordering

REJ-16 uses little-endian byte ordering.

This means the least significant byte is stored at the lowest memory address.

Example:

A 16-bit value:

0x1234

Memory representation:

Address| Stored byte
0x2000| 0x34
0x2001| 0x12

The assembler, simulator and future hardware implementation must follow this convention.

6. Memory Address Register (MAR)

The Memory Address Register holds the address of the memory location currently being accessed.

Responsibilities:

- Hold read addresses.
- Hold write addresses.
- Provide an address to the memory interface.
- Support instruction-fetch and data-access operations.

MAR is 16 bits wide.

7. Memory Data Register (MDR)

The Memory Data Register temporarily holds data transferred between the processor and memory.

Responsibilities:

- Hold data read from memory.
- Hold data waiting to be written.
- Support instruction-fetch operations.
- Support data-transfer operations.

MDR is 16 bits wide.

8. Instruction Fetching

The processor fetches instructions from unified memory using the Program Counter.

The initial instruction-fetch process is:

1. Copy the current PC value into MAR.
2. Read the primary instruction word from memory.
3. Transfer the fetched word into MDR.
4. Load the instruction into IR.
5. Advance PC according to the instruction-fetch rules.

If the instruction contains extension words, the processor fetches those words before executing the instruction.

The exact PC advancement depends on the complete instruction length.

9. Memory Protection and Validation

The initial simulator must validate memory operations.

It must detect:

- Invalid addresses.
- Out-of-range accesses.
- Invalid 16-bit accesses near the end of memory.
- Invalid instruction-fetch addresses.
- Stack boundary violations.

The initial software simulator may provide basic memory validation before advanced protection mechanisms are implemented.

10. Memory Performance

The first REJ-16 implementation will prioritize correctness and predictable behavior over speed.

Future performance improvements may include:

- Instruction caching.
- Data caching.
- Faster memory interfaces.
- Memory access optimization.
- Pipelined instruction fetching.

These are future extensions and are not part of the initial implementation.

11. Future Memory Extensions

Possible extensions include:

- Memory-mapped input/output.
- Read-only memory regions.
- Protected memory regions.
- Interrupt-vector storage.
- Cache memory.
- External memory interfaces.
- Virtual-memory research.

12. Design Status

This document establishes the initial REJ-16 memory architecture.

The precise address allocation, stack region and reserved memory regions will be defined in the memory-map document.