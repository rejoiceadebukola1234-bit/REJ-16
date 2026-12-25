
"""Main REJ-16 CPU implementation."""

from .constants import (
    WORD_MASK,
    WORD_SIZE,
    RESET_PC,
    STACK_START,
    STACK_END,
    FLAG_Z,
    FLAG_C,
    FLAG_N,
    FLAG_V,
    to_signed,
)
from .registers import RegisterFile
from .memory import Memory
from .alu import ALU
from .decoder import InstructionDecoder
from .control_unit import ControlUnit
from .exceptions import (
    REJ16Exception,
    DivisionByZeroError,
    StackOverflowError,
    StackUnderflowError,
    ProcessorHaltedError,
    ProcessorFaultError,
    ExecutionError,
)


class CPU:
    """A software implementation of the REJ-16 processor."""

    def __init__(self):
        self.memory = Memory()
        self.registers = RegisterFile()
        self.alu = ALU()
        self.decoder = InstructionDecoder()
        self.control = ControlUnit(self.registers)

        self.stack_depth = 0
        self.last_instruction = None
        self.last_error = None

        self.reset()

    def reset(self):
        """Reset processor components."""
        self.registers.reset()
        self.alu.reset()
        self.control.reset()

        self.registers.write_special("PC", RESET_PC)
        self.registers.write_special("SP", STACK_END)

        self.stack_depth = 0
        self.last_instruction = None
        self.last_error = None

    def load_program(self, program, start_address=RESET_PC):
        """Load machine-code bytes into memory."""
        self.memory.load_program(program, start_address)
        self.registers.write_special("PC", start_address)
        self.stack_depth = 0
        self.last_instruction = None
        self.last_error = None
        self.control.reset()

    def _fetch_word(self):
        """Fetch one 16-bit word and advance the PC."""
        pc = self.registers.read_special("PC")

        if pc & 1:
            raise ExecutionError(
                f"Instruction address is not word-aligned: 0x{pc:04X}"
            )

        instruction_word = self.memory.read_word(pc)
        self.registers.write_special("IR", instruction_word)
        self.registers.write_special("MAR", pc)
        self.registers.write_special("MDR", instruction_word)

        self.registers.write_special("PC", (pc + WORD_SIZE) & WORD_MASK)
        return instruction_word

    def _fetch_instruction(self):
        """Fetch an instruction and all its extension words."""
        first_word = self._fetch_word()
        decoded = self.decoder.decode(first_word)

        extensions = []
        for _ in range(decoded.length - 1):
            extensions.append(self._fetch_word())

        decoded.extension_words = extensions
        return decoded

    def _set_alu_flags(self, flags):
        """Copy ALU flags into the processor FLAGS register."""
        self.control.update_alu_flags(
            zero=flags["Z"],
            carry=flags["C"],
            negative=flags["N"],
            overflow=flags["V"],
        )

    def _push(self, value):
        """Push one 16-bit value onto the stack."""
        sp = self.registers.read_special("SP")

        if self.stack_depth == 0 and sp != STACK_END:
            raise StackOverflowError(
                "Stack pointer was modified outside the managed stack."
            )

        if sp < STACK_START + WORD_SIZE:
            raise StackOverflowError("REJ-16 stack is full.")

        new_sp = sp - WORD_SIZE
        self.memory.write_word(new_sp, value)
        self.registers.write_special("SP", new_sp)
        self.stack_depth += 1

    def _pop(self):
        """Pop one 16-bit value from the stack."""
        if self.stack_depth <= 0:
            raise StackUnderflowError("REJ-16 stack is empty.")

        sp = self.registers.read_special("SP")
        value = self.memory.read_word(sp)

        self.registers.write_special("SP", sp + WORD_SIZE)
        self.stack_depth -= 1
        return value

    def _execute(self, instruction):
        """Execute one decoded instruction."""
        operation = instruction.mnemonic
        operands = instruction.operands

        if operation == "NOP":
            return

        if operation == "HALT":
            self.control.halt()
            return

        if operation == "MOV":
            destination = operands["destination"]
            source = operands["source"]
            value = self.registers.read(destination)
            self.registers.write(destination, self.registers.read(source))
            return

        if operation == "MOVI":
            destination = operands["destination"]
            self.registers.write(destination, instruction.extension_words[0])
            return

        if operation in ("ADD", "SUB", "MUL", "DIV",
                         "AND", "OR", "XOR", "CMP"):
            destination = operands["destination"]
            source = operands["source"]

            a = self.registers.read(destination)
            b = self.registers.read(source)

            try:
                result, flags = self.alu.execute(operation, a, b)
            except ZeroDivisionError as exc:
                raise DivisionByZeroError(
                    "REJ-16 division by zero."
                ) from exc

            self._set_alu_flags(flags)

            if operation != "CMP":
                self.registers.write(destination, result)
            return

        if operation in ("INC", "DEC", "NOT", "SHL", "SHR"):
            register = operands["register"]
            value = self.registers.read(register)
            amount = operands.get("amount", 1)

            result, flags = self.alu.execute(
                operation, value, amount
            )

            self._set_alu_flags(flags)
            self.registers.write(register, result)
            return

        if operation == "LOAD":
            destination = operands["destination"]
            mode = operands["mode"]

            if mode == "register_indirect":
                address = self.registers.read(operands["base_register"])
            elif mode == "absolute":
                address = instruction.extension_words[0]
            else:
                raise ExecutionError(f"Unsupported LOAD mode: {mode}")

            value = self.memory.read_word(address)
            self.registers.write(destination, value)
            return

        if operation == "STORE":
            source = operands["source"]
            mode = operands["mode"]

            if mode == "register_indirect":
                address = self.registers.read(operands["base_register"])
            elif mode == "absolute":
                address = instruction.extension_words[0]
            else:
                raise ExecutionError(f"Unsupported STORE mode: {mode}")

            self.memory.write_word(
                address,
                self.registers.read(source)
            )
            return

        if operation in ("JMP", "JZ", "JNZ", "JC", "JNC", "CALL"):
            displacement = to_signed(
                instruction.extension_words[0]
            )

            if displacement & 1:
                raise ExecutionError(
                    "Branch displacement must be even."
                )

            should_branch = (
                operation == "CALL"
                or self.control.evaluate_condition(operation)
            )

            if should_branch:
                return_address = self.registers.read_special("PC")
                target = return_address + displacement

                if not 0 <= target <= WORD_MASK:
                    raise ExecutionError(
                        "Branch target is outside the address space."
                    )

                if target & 1:
                    raise ExecutionError(
                        "Branch target must be word-aligned."
                    )

                if operation == "CALL":
                    self._push(return_address)

                self.registers.write_special("PC", target)
            return

        if operation == "PUSH":
            value = self.registers.read(operands["register"])
            self._push(value)
            return

        if operation == "POP":
            value = self._pop()
            self.registers.write(operands["register"], value)
            return

        if operation == "RET":
            return_address = self._pop()
            self.registers.write_special("PC", return_address)
            return

        raise ExecutionError(f"Unknown instruction: {operation}")

    def step(self):
        """Execute one complete instruction."""
        if self.control.is_halted():
            raise ProcessorHaltedError("REJ-16 processor is halted.")

        if self.control.is_faulted():
            raise ProcessorFaultError(
                "REJ-16 processor is in a fault state."
            )

        try:
            self.control.start()
            instruction = self._fetch_instruction()
            self.last_instruction = instruction

            self._execute(instruction)

            if not self.control.is_halted():
                self.control.instruction_count += 1

            return instruction

        except Exception as exc:
            self.last_error = exc
            self.control.fault(exc)

            if isinstance(exc, REJ16Exception):
                raise

            raise ExecutionError(
                f"Instruction execution failed: {exc}"
            ) from exc

    def run(self, max_steps=100000):
        """Execute instructions until HALT or the step limit."""
        if not isinstance(max_steps, int) or max_steps <= 0:
            raise ValueError("max_steps must be a positive integer.")

        executed = 0

        while executed < max_steps:
            if self.control.is_halted():
                break

            self.step()
            executed += 1

        return {
            "executed": executed,
            "halted": self.control.is_halted(),
            "state": self.control.state,
            "pc": self.registers.read_special("PC"),
        }

    def snapshot(self):
        """Return a complete processor-state snapshot."""
        return {
            "state": self.control.state,
            "registers": self.registers.dump(),
            "memory_size": len(self.memory.data),
            "instruction_count": self.control.instruction_count,
            "stack_depth": self.stack_depth,
            "last_instruction": (
                self.last_instruction.mnemonic
                if self.last_instruction else None
            ),
            "last_error": (
                str(self.last_error) if self.last_error else None
            ),
        }

    def dump(self):
        """Print a readable processor-state report."""
        print("===== REJ-16 CPU =====")
        print(f"State: {self.control.state}")
        print(f"Instructions: {self.control.instruction_count}")
        print(f"Stack depth: {self.stack_depth}")
        print("\nRegisters:")
        self.registers.dump()

    def __repr__(self):
        return (
            f"CPU(state={self.control.state}, "
            f"PC=0x{self.registers.read_special('PC'):04X})"
        )
