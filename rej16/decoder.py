"""Instruction decoder for the REJ-16 processor."""

from dataclasses import dataclass, field

from .constants import OPCODES, WORD_MASK
from .exceptions import InvalidInstructionError


SYSTEM_NAMES = {
    0: "NOP",
    1: "HALT",
    2: "RET",
}

ALU_NAMES = {
    0: "ADD",
    1: "SUB",
    2: "MUL",
    3: "DIV",
    4: "AND",
    5: "OR",
    6: "XOR",
    7: "CMP",
}

UNARY_NAMES = {
    0: "INC",
    1: "DEC",
    2: "NOT",
    3: "SHL",
    4: "SHR",
}

BRANCH_NAMES = {
    0: "JMP",
    1: "JZ",
    2: "JNZ",
    3: "JC",
    4: "JNC",
    5: "CALL",
}

STACK_NAMES = {
    0: "PUSH",
    1: "POP",
}


@dataclass
class DecodedInstruction:
    """Decoded REJ-16 instruction."""

    mnemonic: str
    opcode: int
    subopcode: int = 0
    operands: dict = field(default_factory=dict)
    extension_words: list = field(default_factory=list)
    length: int = 1


class InstructionDecoder:
    """Decode 16-bit REJ-16 machine instructions."""

    def decode(self, word):
        if not isinstance(word, int) or not 0 <= word <= WORD_MASK:
            raise InvalidInstructionError(
                "Instruction word must be a 16-bit integer."
            )

        opcode = (word >> 12) & 0xF
        subopcode = 0
        operands = {}
        length = 1

        if opcode == OPCODES["SYSTEM"]:
            subopcode = (word >> 8) & 0xF

            if subopcode not in SYSTEM_NAMES:
                raise InvalidInstructionError(
                    f"Unknown SYSTEM subopcode: {subopcode}"
                )

            mnemonic = SYSTEM_NAMES[subopcode]

        elif opcode == OPCODES["MOV"]:
            destination = (word >> 9) & 0x7
            source = (word >> 6) & 0x7

            mnemonic = "MOV"
            operands = {
                "destination": destination,
                "source": source,
            }

        elif opcode == OPCODES["MOVI"]:
            destination = (word >> 9) & 0x7

            mnemonic = "MOVI"
            operands = {
                "destination": destination,
            }
            length = 2

        elif opcode == OPCODES["ALU"]:
            subopcode = (word >> 8) & 0xF

            if subopcode not in ALU_NAMES:
                raise InvalidInstructionError(
                    f"Unknown ALU subopcode: {subopcode}"
                )

            destination = (word >> 5) & 0x7
            source = (word >> 2) & 0x7

            mnemonic = ALU_NAMES[subopcode]
            operands = {
                "destination": destination,
                "source": source,
            }

        elif opcode == OPCODES["UNARY"]:
            subopcode = (word >> 8) & 0xF

            if subopcode not in UNARY_NAMES:
                raise InvalidInstructionError(
                    f"Unknown UNARY subopcode: {subopcode}"
                )

            register = (word >> 5) & 0x7
            amount = word & 0x1F

            mnemonic = UNARY_NAMES[subopcode]
            operands = {
                "register": register,
                "amount": amount if mnemonic in ("SHL", "SHR") else 1,
            }

        elif opcode in (OPCODES["LOAD"], OPCODES["STORE"]):
            register = (word >> 9) & 0x7
            mode = (word >> 7) & 0x3
            base_register = (word >> 4) & 0x7

            if mode not in (0, 1):
                raise InvalidInstructionError(
                    f"Invalid memory addressing mode: {mode}"
                )

            mnemonic = "LOAD" if opcode == OPCODES["LOAD"] else "STORE"

            operands = {
                "mode": (
                    "register_indirect" if mode == 0 else "absolute"
                ),
                "base_register": base_register,
            }

            if mnemonic == "LOAD":
                operands["destination"] = register
            else:
                operands["source"] = register

            if mode == 1:
                length = 2

        elif opcode == OPCODES["BRANCH"]:
            subopcode = (word >> 8) & 0xF

            if subopcode not in BRANCH_NAMES:
                raise InvalidInstructionError(
                    f"Unknown BRANCH subopcode: {subopcode}"
                )

            mnemonic = BRANCH_NAMES[subopcode]
            length = 2

        elif opcode == OPCODES["STACK"]:
            subopcode = (word >> 8) & 0xF

            if subopcode not in STACK_NAMES:
                raise InvalidInstructionError(
                    f"Unknown STACK subopcode: {subopcode}"
                )

            register = (word >> 5) & 0x7

            mnemonic = STACK_NAMES[subopcode]
            operands = {
                "register": register,
            }

        else:
            raise InvalidInstructionError(
                f"Unknown REJ-16 opcode: {opcode}"
            )

        return DecodedInstruction(
            mnemonic=mnemonic,
            opcode=opcode,
            subopcode=subopcode,
            operands=operands,
            length=length,
        )

    def decode_program(self, words):
        """Decode a sequence of instruction words."""
        instructions = []
        index = 0

        while index < len(words):
            instruction = self.decode(words[index])

            if index + instruction.length > len(words):
                raise InvalidInstructionError(
                    "Incomplete instruction: missing extension word."
                )

            instruction.extension_words = list(
                words[index + 1:index + instruction.length]
            )

            instructions.append(instruction)
            index += instruction.length

        return instructions