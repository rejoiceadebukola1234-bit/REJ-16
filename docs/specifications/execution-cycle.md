REJ-16 Execution Cycle

1. Introduction

The execution cycle defines the sequence of operations performed by the REJ-16 processor when executing machine instructions.

The processor uses a Fetch–Decode–Execute–Writeback model.

The Control Unit coordinates each stage.

2. Execution Stages

The initial execution cycle contains five stages:

1. Fetch.
2. Decode.
3. Operand Fetch.
4. Execute.
5. Writeback.

Not every instruction requires a separate memory operand-fetch operation or register writeback.

3. Fetch Stage

The processor retrieves the next instruction from memory.

Operations:

1. Copy PC into MAR.
2. Read the 16-bit instruction word from memory.
3. Transfer the word into MDR.
4. Copy MDR into IR.
5. Advance PC by the size of the fetched word.

Conceptual representation:

MAR = PC
MDR = MEMORY[MAR]
IR = MDR
PC = PC + 2

The PC advances by two bytes because each primary instruction word is 16 bits.

4. Decode Stage

The Control Unit interprets the instruction stored in IR.

It identifies:

- Opcode.
- Destination register.
- Source register.
- Addressing mode.
- Instruction-specific fields.

The decoder determines whether the instruction requires additional extension words.

5. Extension-Word Fetch

Some instructions require additional information.

Examples include:

- Immediate values.
- Direct memory addresses.
- Relative branch offsets.

For every required extension word:

1. Read the word at the current PC.
2. Store it in the appropriate temporary instruction data.
3. Advance PC by two bytes.

The decoder must determine the complete instruction length before execution.

6. Operand Fetch Stage

The processor retrieves the operands required by the instruction.

Depending on the addressing mode, operands may come from:

- General-purpose registers.
- Immediate extension words.
- Memory.
- Register-indirect memory addresses.

The processor must validate all memory addresses before accessing them.

7. Execute Stage

The processor performs the operation specified by the instruction.

Examples:

Addition

R1 = R1 + R2

Subtraction

R1 = R1 - R2

Comparison

TEMP = R1 - R2

CMP updates flags without changing either source register.

Branch

The processor evaluates the branch condition and determines whether to change PC.

Memory Load

The processor retrieves data from memory.

8. Writeback Stage

The processor stores the result in its destination.

Possible destinations include:

- General-purpose registers.
- Memory.
- Special-purpose registers where explicitly permitted.

The processor updates status flags according to the instruction's documented behavior.

Instructions that do not produce a destination value may not require writeback.

9. Program Counter Management

The Program Counter identifies the next instruction-stream address.

For REJ-16:

- Each instruction word is 16 bits.
- Each instruction word occupies two bytes.
- Instructions may contain extension words.
- PC advancement depends on the total instruction length.
- Branches and calls may replace the sequential PC value.

The PC must never be advanced using an assumed instruction length when the instruction requires additional words.

10. Memory Interaction

The Memory Address Register and Memory Data Register support communication with memory.

The processor uses MAR to identify an address and MDR to temporarily hold transferred data.

The initial simulator performs memory operations sequentially.

11. Control Unit States

The Control Unit will coordinate the following conceptual states:

State| Purpose
FETCH| Retrieve primary instruction word
DECODE| Interpret instruction
EXTENSION_FETCH| Retrieve additional instruction words
OPERAND_FETCH| Retrieve required operands
EXECUTE| Perform instruction operation
WRITEBACK| Store results
HALTED| Stop normal execution
EXCEPTION| Handle a processor error

12. Execution Loop

The conceptual processor loop is:

INITIALIZE CPU

WHILE CPU IS RUNNING:

    FETCH INSTRUCTION

    DECODE INSTRUCTION

    FETCH EXTENSION WORDS IF REQUIRED

    FETCH OPERANDS

    EXECUTE INSTRUCTION

    WRITE BACK RESULTS

    HANDLE EXCEPTIONS IF REQUIRED

END WHILE

13. Halt Behavior

When the processor executes HALT:

- The processor enters the HALTED state.
- Normal instruction fetching stops.
- The current execution state is preserved.
- Execution can resume through a defined reset or future supported interrupt mechanism.

14. Exception Handling

An exception may occur because of:

- Invalid opcode.
- Invalid operands.
- Division by zero.
- Invalid memory access.
- Stack overflow.
- Stack underflow.

The initial simulator must report these errors clearly.

The complete exception-handling mechanism will be defined separately.

15. Execution Testing Requirements

The simulator must eventually test:

1. Sequential instruction execution.
2. Correct PC advancement.
3. Instructions with extension words.
4. Register-to-register operations.
5. Memory operations.
6. Conditional branches.
7. Subroutine calls and returns.
8. HALT behavior.
9. Invalid instructions.
10. Exception handling.

16. Design Status

This document defines the initial REJ-16 execution model.

The fetch and decode stages must remain consistent with the final instruction encoding.

The simulator must implement the documented execution order and preserve the architectural state correctly.