"""Instruction decoder for the REJ-16 processor."""

from dataclasses import dataclass, field

from .constants import (
    OPCODES,
    SYSTEM_SUBOPCODES,
    ALU_SUBOPCODES,
    UNARY_SUBOPCODES,
    BRANCH_SUBOPCODES,
    STACK_SUBOPCODES,
    OPCODE_SHIFT,
    SUBOPCODE_SHIFT,
    WORD_MASK,
)


class InstructionDecodeError(Exception):
    """Raised when an instruction cannot be decoded."""


@dataclass
class DecodedInstruction:
    """Represents one decoded REJ-16 instruction."""

    mnemonic: str
    opcode: int
    subopcode: int = 0
    destination: int = 0
    source: int = 0
    immediate: int = 0
    addressing_mode: int = 0
    extension_words: list = field(default_factory=list)
    length: int = 2


class InstructionDecoder:
    """Decodes 16-bit REJ-16 machine instructions."""

    def __init__(self):
        self.opcode_names = {
            value: key for key, value in OPCODES.items()
        }

        self.subopcode_names = {
            "SYSTEM": {
                value: key for key, value in SYSTEM_SUBOPCODES.items()
            },
            "ALU": {
                value: key for key, value in ALU_SUBOPCODES.items()
            },
            "UNARY": {
                value: key for key, value in UNARY_SUBOPCODES.items()
            },
            "BRANCH": {
                value: key for key, value in BRANCH_SUBOPCODES.items()
            },
            "STACK": {
                value: key for key, value in STACK_SUBOPCODES.items()
            },
        }

    def decode(self, instruction):
        if not isinstance(instruction, int):
            raise InstructionDecodeError(
                "Instruction must be an integer."
            )

        instruction &= WORD_MASK

        opcode = (instruction >> OPCODE_SHIFT) & 0xF
        group = self.opcode_names.get(opcode)

        if group is None:
            raise InstructionDecodeError(
                f"Unknown opcode: 0x{opcode:X}"
            )

        subopcode = (instruction >> SUBOPCODE_SHIFT) & 0xF
        destination = (instruction >> 4) & 0xF
        source = instruction & 0xF

        if group == "SYSTEM":
            mnemonic = self._get_subopcode("SYSTEM", subopcode)

        elif group == "MOV":
            mnemonic = "MOV"

        elif group == "MOVI":
            mnemonic = "MOVI"

        elif group == "ALU":
            mnemonic = self._get_subopcode("ALU", subopcode)

        elif group == "UNARY":
            mnemonic = self._get_subopcode("UNARY", subopcode)

        elif group == "LOAD":
            mnemonic = "LOAD"

        elif group == "STORE":
            mnemonic = "STORE"

        elif group == "BRANCH":
            mnemonic = self._get_subopcode("BRANCH", subopcode)

        elif group == "STACK":
            mnemonic = self._get_subopcode("STACK", subopcode)

        else:
            raise InstructionDecodeError(
                f"Unsupported instruction group: {group}"
            )

        return DecodedInstruction(
            mnemonic=mnemonic,
            opcode=opcode,
            subopcode=subopcode,
            destination=destination,
            source=source,
            addressing_mode=source & 0x3,
            length=2,
        )

    def _get_subopcode(self, group, subopcode):
        names = self.subopcode_names.get(group, {})
        mnemonic = names.get(subopcode)

        if mnemonic is None:
            raise InstructionDecodeError(
                f"Unknown {group} subopcode: 0x{subopcode:X}"
            )

        return mnemonic