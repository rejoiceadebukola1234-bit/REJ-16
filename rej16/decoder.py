"""
REJ-16 Processor
Instruction Decoder

Decodes 16-bit instruction words into structured instructions.

ISA Version: 1
"""

from dataclasses import dataclass

from .constants import (
OPCODE_MASK,
OPCODE_SHIFT,
OPCODE_SYSTEM,
OPCODE_MOV,
OPCODE_MOVI,
OPCODE_ALU,
OPCODE_UNARY,
OPCODE_LOAD,
OPCODE_STORE,
OPCODE_BRANCH,
OPCODE_STACK,
)

class DecodeError(Exception):
"""Raised when an instruction cannot be decoded."""

@dataclass
class DecodedInstruction:
"""Structured representation of a decoded instruction."""

opcode: int
operation: str
fields: dict
length: int = 1

def __repr__(self):
    return (
        f"DecodedInstruction("
        f"operation={self.operation}, "
        f"fields={self.fields}, "
        f"length={self.length})"
    )

class InstructionDecoder:
"""Decodes REJ-16 instruction words."""

SYSTEM_OPERATIONS = {
    0b0000: "NOP",
    0b0001: "HALT",
    0b0010: "RET",
}

ALU_OPERATIONS = {
    0b0000: "ADD",
    0b0001: "SUB",
    0b0010: "MUL",
    0b0011: "DIV",
    0b0100: "AND",
    0b0101: "OR",
    0b0110: "XOR",
    0b0111: "CMP",
}

UNARY_OPERATIONS = {
    0b0000: "INC",
    0b0001: "DEC",
    0b0010: "NOT",
    0b0011: "SHL",
    0b0100: "SHR",
}

BRANCH_OPERATIONS = {
    0b0000: "JMP",
    0b0001: "JZ",
    0b0010: "JNZ",
    0b0011: "JC",
    0b0100: "JNC",
    0b0101: "CALL",
}

STACK_OPERATIONS = {
    0b0000: "PUSH",
    0b0001: "POP",
}

def decode(self, word: int) -> DecodedInstruction:
    """Decode one 16-bit instruction word."""

    if not isinstance(word, int) or isinstance(word, bool):
        raise DecodeError("Instruction word must be an integer.")

    if not 0 <= word <= 0xFFFF:
        raise DecodeError(
            f"Instruction word out of range: {word}"
        )

    opcode = (word & OPCODE_MASK) >> OPCODE_SHIFT

    decoders = {
        OPCODE_SYSTEM: self._decode_system,
        OPCODE_MOV: self._decode_mov,
        OPCODE_MOVI: self._decode_movi,
        OPCODE_ALU: self._decode_alu,
        OPCODE_UNARY: self._decode_unary,
        OPCODE_LOAD: self._decode_load,
        OPCODE_STORE: self._decode_store,
        OPCODE_BRANCH: self._decode_branch,
        OPCODE_STACK: self._decode_stack,
    }

    if opcode not in decoders:
        raise DecodeError(
            f"Unknown primary opcode: {opcode:04b}"
        )

    return decoders[opcode](word)

def _decode_system(self, word):
    subopcode = (word >> 8) & 0xF

    if word & 0xFF:
        raise DecodeError("SYSTEM reserved bits must be zero.")

    operation = self.SYSTEM_OPERATIONS.get(subopcode)

    if operation is None:
        raise DecodeError(
            f"Unknown SYSTEM operation: {subopcode:04b}"
        )

    return DecodedInstruction(
        opcode=OPCODE_SYSTEM,
        operation=operation,
        fields={},
    )

def _decode_mov(self, word):
    destination = (word >> 9) & 0x7
    source = (word >> 6) & 0x7

    if word & 0x3F:
        raise DecodeError("MOV reserved bits must be zero.")

    return DecodedInstruction(
        OPCODE_MOV,
        "MOV",
        {
            "destination": destination,
            "source": source,
        },
    )

def _decode_movi(self, word):
    destination = (word >> 9) & 0x7

    if word & 0x1FF:
        raise DecodeError("MOVI reserved bits must be zero.")

    return DecodedInstruction(
        OPCODE_MOVI,
        "MOVI",
        {"destination": destination},
        length=2,
    )

def _decode_alu(self, word):
    subopcode = (word >> 8) & 0xF
    destination = (word >> 5) & 0x7
    source = (word >> 2) & 0x7

    if word & 0x3:
        raise DecodeError("ALU reserved bits must be zero.")

    operation = self.ALU_OPERATIONS.get(subopcode)

    if operation is None:
        raise DecodeError(
            f"Unknown ALU operation: {subopcode:04b}"
        )

    return DecodedInstruction(
        OPCODE_ALU,
        operation,
        {
            "destination": destination,
            "source": source,
        },
    )

def _decode_unary(self, word):
    subopcode = (word >> 8) & 0xF
    register = (word >> 5) & 0x7
    parameter = word & 0x1F

    operation = self.UNARY_OPERATIONS.get(subopcode)

    if operation is None:
        raise DecodeError(
            f"Unknown UNARY operation: {subopcode:04b}"
        )

    if operation in ("INC", "DEC", "NOT") and parameter != 0:
        raise DecodeError(
            f"{operation} reserved parameter must be zero."
        )

    return DecodedInstruction(
        OPCODE_UNARY,
        operation,
        {
            "register": register,
            "parameter": parameter,
        },
    )

def _decode_load(self, word):
    destination = (word >> 9) & 0x7
    mode = (word >> 7) & 0x3
    base_register = (word >> 4) & 0x7

    if mode == 0b00:
        if word & 0xF:
            raise DecodeError("LOAD reserved bits must be zero.")

        return DecodedInstruction(
            OPCODE_LOAD,
            "LOAD",
            {
                "destination": destination,
                "mode": mode,
                "base_register": base_register,
            },
        )

    if mode == 0b01:
        if word & 0x7F:
            raise DecodeError("LOAD reserved bits must be zero.")

        return DecodedInstruction(
            OPCODE_LOAD,
            "LOAD",
            {
                "destination": destination,
                "mode": mode,
            },
            length=2,
        )

    raise DecodeError("Unsupported LOAD addressing mode.")

def _decode_store(self, word):
    source = (word >> 9) & 0x7
    mode = (word >> 7) & 0x3
    base_register = (word >> 4) & 0x7

    if mode == 0b00:
        if word & 0xF:
            raise DecodeError("STORE reserved bits must be zero.")

        return DecodedInstruction(
            OPCODE_STORE,
            "STORE",
            {
                "source": source,
                "mode": mode,
                "base_register": base_register,
            },
        )

    if mode == 0b01:
        if word & 0x7F:
            raise DecodeError("STORE reserved bits must be zero.")

        return DecodedInstruction(
            OPCODE_STORE,
            "STORE",
            {
                "source": source,
                "mode": mode,
            },
            length=2,
        )

    raise DecodeError("Unsupported STORE addressing mode.")

def _decode_branch(self, word):
    subopcode = (word >> 8) & 0xF

    if word & 0xFF:
        raise DecodeError("BRANCH reserved bits must be zero.")

    operation = self.BRANCH_OPERATIONS.get(subopcode)

    if operation is None:
        raise DecodeError(
            f"Unknown BRANCH operation: {subopcode:04b}"
        )

    return DecodedInstruction(
        OPCODE_BRANCH,
        operation,
        {},
        length=2,
    )

def _decode_stack(self, word):
    subopcode = (word >> 8) & 0xF
    register = (word >> 5) & 0x7

    if word & 0x1F:
        raise DecodeError("STACK reserved bits must be zero.")

    operation = self.STACK_OPERATIONS.get(subopcode)

    if operation is None:
        raise DecodeError(
            f"Unknown STACK operation: {subopcode:04b}"
        )

    return DecodedInstruction(
        OPCODE_STACK,
        operation,
        {"register": register},
    )