
"""Machine-code assembler for the REJ-16 processor."""

from dataclasses import dataclass

from .lexer import Lexer
from .parser import Parser, Instruction, Label, Operand, ParserError

from rej16.constants import (
    OPCODES,
    WORD_MASK,
)


class AssemblerError(Exception):
    """Raised when assembly cannot be translated into machine code."""


@dataclass
class AssemblyResult:
    """Result returned by the REJ-16 assembler."""

    words: list
    machine_code: bytes
    labels: dict

    def __repr__(self):
        return (
            f"AssemblyResult(words={len(self.words)}, "
            f"bytes={len(self.machine_code)}, labels={len(self.labels)})"
        )


class Assembler:
    """Two-pass assembler for REJ-16 assembly programs."""

    REGISTER_MAP = {
        f"R{i}": i for i in range(8)
    }

    SYSTEM_SUBOPCODES = {
        "NOP": 0,
        "HALT": 1,
        "RET": 2,
    }

    ALU_SUBOPCODES = {
        "ADD": 0,
        "SUB": 1,
        "MUL": 2,
        "DIV": 3,
        "AND": 4,
        "OR": 5,
        "XOR": 6,
        "CMP": 7,
    }

    UNARY_SUBOPCODES = {
        "INC": 0,
        "DEC": 1,
        "NOT": 2,
        "SHL": 3,
        "SHR": 4,
    }

    BRANCH_SUBOPCODES = {
        "JMP": 0,
        "JZ": 1,
        "JNZ": 2,
        "JC": 3,
        "JNC": 4,
        "CALL": 5,
    }

    STACK_SUBOPCODES = {
        "PUSH": 0,
        "POP": 1,
    }

    def __init__(self, start_address=0x0200):
        if not isinstance(start_address, int):
            raise TypeError("Start address must be an integer.")

        if not 0 <= start_address <= WORD_MASK:
            raise ValueError("Start address is outside the address space.")

        if start_address & 1:
            raise ValueError("Start address must be word-aligned.")

        self.start_address = start_address
        self.labels = {}
        self.words = []

    def _parse(self, source):
        try:
            tokens = Lexer(source).tokenize()
            return Parser(tokens).parse()
        except ParserError as exc:
            raise AssemblerError(str(exc)) from exc
        except Exception as exc:
            raise AssemblerError(str(exc)) from exc

    def _instruction_size(self, instruction):
        """Return instruction size in 16-bit words."""
        mnemonic = instruction.mnemonic

        if mnemonic in ("MOVI", "BRANCH_PLACEHOLDER"):
            return 2

        if mnemonic in ("JMP", "JZ", "JNZ", "JC", "JNC", "CALL"):
            return 2

        if mnemonic in ("LOAD", "STORE"):
            if len(instruction.operands) >= 2:
                address = instruction.operands[1]

                if address.kind == "immediate":
                    return 2

        return 1

    def _first_pass(self, program):
        """Collect labels and calculate instruction addresses."""
        self.labels = {}
        address = self.start_address

        for statement in program.statements:
            if isinstance(statement, Label):
                name = statement.name.upper()

                if name in self.labels:
                    raise AssemblerError(
                        f"Duplicate label {statement.name!r} "
                        f"at line {statement.line}."
                    )

                self.labels[name] = address
                continue

            if isinstance(statement, Instruction):
                address += self._instruction_size(statement) * 2

                if address > 0x10000:
                    raise AssemblerError(
                        "Program exceeds the REJ-16 address space."
                    )

        return address

    def _register(self, operand, line):
        if operand.kind != "register":
            raise AssemblerError(
                f"Expected a register at line {line}."
            )

        name = operand.value.upper()

        if name not in self.REGISTER_MAP:
            raise AssemblerError(
                f"Invalid register {name!r} at line {line}."
            )

        return self.REGISTER_MAP[name]

    def _value(self, operand, line):
        if operand.kind == "immediate":
            return operand.value

        if operand.kind == "identifier":
            name = operand.value.upper()

            if name not in self.labels:
                raise AssemblerError(
                    f"Undefined label {operand.value!r} at line {line}."
                )

            return self.labels[name]

        raise AssemblerError(
            f"Expected an immediate value or label at line {line}."
        )

    def _require_operands(self, instruction, count):
        if len(instruction.operands) != count:
            raise AssemblerError(
                f"{instruction.mnemonic} expects {count} operand(s), "
                f"but received {len(instruction.operands)} "
                f"at line {instruction.line}."
            )

    def _encode(self, instruction, address):
        mnemonic = instruction.mnemonic
        operands = instruction.operands
        line = instruction.line

        if mnemonic in self.SYSTEM_SUBOPCODES:
            self._require_operands(instruction, 0)

            return [
                (OPCODES["SYSTEM"] << 12)
                | (self.SYSTEM_SUBOPCODES[mnemonic] << 8)
            ]

        if mnemonic == "MOV":
            self._require_operands(instruction, 2)

            destination = self._register(operands[0], line)
            source = self._register(operands[1], line)

            return [
                (OPCODES["MOV"] << 12)
                | (destination << 9)
                | (source << 6)
            ]

        if mnemonic == "MOVI":
            self._require_operands(instruction, 2)

            destination = self._register(operands[0], line)
            value = self._value(operands[1], line)

            if not 0 <= value <= WORD_MASK:
                raise AssemblerError(
                    f"MOVI value must be between 0 and 65535 "
                    f"at line {line}."
                )

            return [
                (OPCODES["MOVI"] << 12)
                | (destination << 9),
                value,
            ]

        if mnemonic in self.ALU_SUBOPCODES:
            self._require_operands(instruction, 2)

            destination = self._register(operands[0], line)
            source = self._register(operands[1], line)

            return [
                (OPCODES["ALU"] << 12)
                | (self.ALU_SUBOPCODES[mnemonic] << 8)
                | (destination << 5)
                | (source << 2)
            ]

        if mnemonic in self.UNARY_SUBOPCODES:
            if mnemonic in ("SHL", "SHR"):
                self._require_operands(instruction, 2)

                register = self._register(operands[0], line)
                amount = self._value(operands[1], line)

                if not 0 <= amount <= 31:
                    raise AssemblerError(
                        f"Shift amount must be between 0 and 31 "
                        f"at line {line}."
                    )
            else:
                self._require_operands(instruction, 1)
                register = self._register(operands[0], line)
                amount = 0

            return [
                (OPCODES["UNARY"] << 12)
                | (self.UNARY_SUBOPCODES[mnemonic] << 8)
                | (register << 5)
                | amount
            ]

        if mnemonic in ("LOAD", "STORE"):
            self._require_operands(instruction, 2)

            first_register = self._register(operands[0], line)
            memory_operand = operands[1]

            if memory_operand.kind == "register_indirect":
                base_name = memory_operand.value.upper()
                base = self.REGISTER_MAP.get(base_name)

                if base is None:
                    raise AssemblerError(
                        f"Invalid base register {base_name!r} "
                        f"at line {line}."
                    )

                mode = 0
                extension = None

            else:
                mode = 1
                base = 0
                extension = self._value(memory_operand, line)

                if not 0 <= extension <= WORD_MASK:
                    raise AssemblerError(
                        f"Memory address out of range at line {line}."
                    )

            opcode_name = "LOAD" if mnemonic == "LOAD" else "STORE"

            word = (
                (OPCODES[opcode_name] << 12)
                | (first_register << 9)
                | (mode << 7)
                | (base << 4)
            )

            if extension is None:
                return [word]

            return [word, extension]

        if mnemonic in self.BRANCH_SUBOPCODES:
            self._require_operands(instruction, 1)

            target = self._value(operands[0], line)
            return_address = address + 4
            displacement = target - return_address

            if not -32768 <= displacement <= 32767:
                raise AssemblerError(
                    f"Branch displacement is out of range at line {line}."
                )

            if displacement & 1:
                raise AssemblerError(
                    f"Branch target must be word-aligned at line {line}."
                )

            return [
                (OPCODES["BRANCH"] << 12)
                | (self.BRANCH_SUBOPCODES[mnemonic] << 8),
                displacement & WORD_MASK,
            ]

        if mnemonic in self.STACK_SUBOPCODES:
            self._require_operands(instruction, 1)

            register = self._register(operands[0], line)

            return [
                (OPCODES["STACK"] << 12)
                | (self.STACK_SUBOPCODES[mnemonic] << 8)
                | (register << 5)
            ]

        raise AssemblerError(
            f"Unknown instruction {mnemonic!r} at line {line}."
        )

    def assemble(self, source):
        """Assemble source code into machine-code bytes."""
        program = self._parse(source)

        self._first_pass(program)

        words = []
        address = self.start_address

        for statement in program.statements:
            if isinstance(statement, Label):
                continue

            encoded = self._encode(statement, address)
            words.extend(encoded)
            address += len(encoded) * 2

        machine_code = bytearray()

        for word in words:
            machine_code.extend(
                int(word).to_bytes(2, byteorder="little")
            )

        self.words = words

        return AssemblyResult(
            words=words,
            machine_code=bytes(machine_code),
            labels=dict(self.labels),
        )


def assemble(source, start_address=0x0200):
    """Convenience function for assembling REJ-16 source."""
    return Assembler(start_address).assemble(source)
