REJ-16 Memory Map

1. Introduction

The REJ-16 memory map defines how the processor's 64 KiB address space is organized.

It assigns specific address ranges to program instructions, application data, stack storage and reserved system areas.

The initial memory map is designed for the software simulator and may be expanded in future hardware implementations.

2. Total Address Space

REJ-16 uses a 16-bit address bus.

Therefore, its address space contains 65,536 individually addressable bytes.

Property| Value
Address width| 16 bits
First address| 0x0000
Last address| 0xFFFF
Total capacity| 65,536 bytes
Total capacity in KiB| 64 KiB

3. Proposed Memory Layout

The initial memory layout is:

Address Range| Size| Region| Purpose
0x0000–0x00FF| 256 B| System Reserved| Reserved processor and system data
0x0100–0x01FF| 256 B| Interrupt Vector Table| Future interrupt and exception vectors
0x0200–0x7FFF| 31.5 KiB| Program Memory| Program instructions and constants
0x8000–0xEFFF| 28 KiB| Data Memory| Variables and application data
0xF000–0xFEFF| 3.75 KiB| Stack Region| Stack storage
0xFF00–0xFFFF| 256 B| Reserved| Future system extensions

These are proposed logical regions within unified memory. They do not represent physically separate memory devices.

4. System Reserved Region

Address range: 0x0000–0x00FF

This region is reserved for future system-level functionality.

Possible uses include:

- Processor configuration data.
- System information.
- Reserved control structures.
- Future hardware-specific definitions.

The initial simulator does not require all these functions to be implemented.

5. Interrupt Vector Table

Address range: 0x0100–0x01FF

This region is reserved for future interrupt and exception vector information.

Possible entries include:

- Reset-related system information.
- Invalid-instruction exception.
- Division-by-zero exception.
- Memory-access exception.
- Hardware interrupt handlers.

The vector entry format and exact addresses will be defined when the interrupt architecture is designed.

6. Program Memory Region

Address range: 0x0200–0x7FFF

This region is intended for executable programs and constants.

It contains:

- Machine-code instructions.
- Instruction extension words.
- Read-only program constants.
- Program labels and associated addresses.

The assembler and program loader must ensure that program images fit within the permitted region.

7. Data Memory Region

Address range: 0x8000–0xEFFF

This region is intended for application data.

Possible contents include:

- Variables.
- Arrays.
- Buffers.
- Runtime data structures.
- Dynamically allocated memory.

The initial simulator may provide direct memory access without a dynamic memory allocator.

8. Stack Region

Address range: 0xF000–0xFEFF

This region is reserved for stack operations.

The stack grows toward lower memory addresses.

The initial stack pointer is proposed to begin at:

0xFF00

A push operation must move the stack pointer downward before storing the new value.

A pop operation must retrieve the stored value and move the stack pointer upward.

The stack must not cross its assigned lower boundary.

9. Final Reserved Region

Address range: 0xFF00–0xFFFF

This region is reserved for future system extensions.

Possible uses include:

- Memory-mapped peripheral registers.
- Hardware configuration.
- Future debugging interfaces.
- Processor-specific control information.

No peripheral behavior is assumed to exist in the initial simulator.

10. Memory Access Rules

The initial memory model must enforce these rules:

1. Every memory access must use a valid 16-bit address.
2. Byte operations access one byte.
3. Word operations access two consecutive bytes.
4. Word operations must not cross the end of the address space.
5. Stack operations must remain inside the stack region.
6. Program loading must respect the program region.
7. Reserved regions must follow their documented access policy.

11. Memory Map Validation

The simulator must eventually provide tests for:

- Lowest valid memory address.
- Highest valid memory address.
- Program-region boundaries.
- Data-region boundaries.
- Stack-region boundaries.
- Invalid memory access.
- Invalid word access.
- Stack overflow and underflow.

12. Future Extensions

The memory map may change to support:

- Memory-mapped input/output.
- Protected program and data regions.
- Hardware peripherals.
- Additional system memory.
- Advanced interrupt handling.
- External memory devices.

Any change must be documented and remain consistent with the processor's 16-bit address space.

13. Design Status

This memory map is a proposed initial layout.

Before implementing the memory loader and stack operations, the access permissions, stack boundary conventions and reserved-region behavior must be finalized.

The memory map must remain consistent across the assembler, simulator, debugger and future hardware implementation.