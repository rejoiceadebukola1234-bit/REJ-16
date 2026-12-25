"""Arithmetic Logic Unit for the REJ-16 processor."""

from .constants import (
    WORD_MASK,
    FLAG_Z,
    FLAG_C,
    FLAG_N,
    FLAG_V,
)


class ALU:
    """REJ-16 16-bit Arithmetic Logic Unit."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.result = 0
        self.carry = False
        self.overflow = False
        self.zero = True
        self.negative = False

    def _update_flags(self, result, carry=False, overflow=False):
        result &= WORD_MASK

        self.result = result
        self.carry = bool(carry)
        self.overflow = bool(overflow)
        self.zero = result == 0
        self.negative = bool(result & 0x8000)

        return result

    def add(self, a, b):
        a &= WORD_MASK
        b &= WORD_MASK

        full_result = a + b
        result = full_result & WORD_MASK

        overflow = (
            (~(a ^ b) & (a ^ result) & 0x8000) != 0
        )

        return self._update_flags(
            result,
            carry=full_result > WORD_MASK,
            overflow=overflow,
        )

    def subtract(self, a, b):
        a &= WORD_MASK
        b &= WORD_MASK

        result = (a - b) & WORD_MASK
        carry = a >= b

        overflow = (
            ((a ^ b) & (a ^ result) & 0x8000) != 0
        )

        return self._update_flags(
            result,
            carry=carry,
            overflow=overflow,
        )

    def multiply(self, a, b):
        full_result = (a & WORD_MASK) * (b & WORD_MASK)

        return self._update_flags(
            full_result & WORD_MASK,
            carry=full_result > WORD_MASK,
        )

    def divide(self, a, b):
        a &= WORD_MASK
        b &= WORD_MASK

        if b == 0:
            raise ZeroDivisionError("REJ-16 division by zero.")

        return self._update_flags(a // b)

    def bitwise_and(self, a, b):
        return self._update_flags(
            (a & WORD_MASK) & (b & WORD_MASK)
        )

    def bitwise_or(self, a, b):
        return self._update_flags(
            (a & WORD_MASK) | (b & WORD_MASK)
        )

    def bitwise_xor(self, a, b):
        return self._update_flags(
            (a & WORD_MASK) ^ (b & WORD_MASK)
        )

    def increment(self, value):
        return self.add(value, 1)

    def decrement(self, value):
        return self.subtract(value, 1)

    def bitwise_not(self, value):
        return self._update_flags(~value & WORD_MASK)

    def shift_left(self, value):
        value &= WORD_MASK
        carry = bool(value & 0x8000)

        return self._update_flags(
            (value << 1) & WORD_MASK,
            carry=carry,
        )

    def shift_right(self, value):
        value &= WORD_MASK
        carry = bool(value & 0x0001)

        return self._update_flags(
            value >> 1,
            carry=carry,
        )

    def compare(self, a, b):
        return self.subtract(a, b)

    def execute(self, operation, a, b=None):
        operation = operation.upper()

        operations = {
            "ADD": lambda: self.add(a, b),
            "SUB": lambda: self.subtract(a, b),
            "MUL": lambda: self.multiply(a, b),
            "DIV": lambda: self.divide(a, b),
            "AND": lambda: self.bitwise_and(a, b),
            "OR": lambda: self.bitwise_or(a, b),
            "XOR": lambda: self.bitwise_xor(a, b),
            "CMP": lambda: self.compare(a, b),
            "INC": lambda: self.increment(a),
            "DEC": lambda: self.decrement(a),
            "NOT": lambda: self.bitwise_not(a),
            "SHL": lambda: self.shift_left(a),
            "SHR": lambda: self.shift_right(a),
        }

        if operation not in operations:
            raise ValueError(f"Unknown ALU operation: {operation}")

        return operations[operation]()

    def get_flags(self):
        flags = 0

        if self.zero:
            flags |= FLAG_Z
        if self.carry:
            flags |= FLAG_C
        if self.negative:
            flags |= FLAG_N
        if self.overflow:
            flags |= FLAG_V

        return flags