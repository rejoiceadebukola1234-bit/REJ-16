"""Arithmetic Logic Unit for the REJ-16 processor."""

from .constants import WORD_MASK, WORD_BITS, to_signed


class ALU:
    """16-bit arithmetic and logic unit."""

    def __init__(self):
        self.reset()

    def reset(self):
        """Reset ALU state."""
        self.result = 0
        self.carry = False
        self.overflow = False
        self.zero = True
        self.negative = False

    def _flags(self, result, carry=False, overflow=False):
        """Calculate the four processor flags."""
        result &= WORD_MASK

        flags = {
            "Z": result == 0,
            "C": bool(carry),
            "N": bool(result & (1 << (WORD_BITS - 1))),
            "V": bool(overflow),
        }

        self.result = result
        self.carry = flags["C"]
        self.overflow = flags["V"]
        self.zero = flags["Z"]
        self.negative = flags["N"]

        return flags

    def execute(self, operation, a, b=None):
        """Execute an ALU operation and return (result, flags)."""
        operation = operation.upper()

        a &= WORD_MASK

        if b is not None:
            b &= WORD_MASK

        carry = False
        overflow = False

        if operation == "ADD":
            if b is None:
                raise ValueError("ADD requires two operands.")

            full_result = a + b
            result = full_result & WORD_MASK
            carry = full_result > WORD_MASK

            signed_result = to_signed(a) + to_signed(b)
            overflow = not (
                -32768 <= signed_result <= 32767
            )

        elif operation == "SUB":
            if b is None:
                raise ValueError("SUB requires two operands.")

            result = (a - b) & WORD_MASK
            carry = a >= b

            signed_result = to_signed(a) - to_signed(b)
            overflow = not (
                -32768 <= signed_result <= 32767
            )

        elif operation == "MUL":
            if b is None:
                raise ValueError("MUL requires two operands.")

            full_result = a * b
            result = full_result & WORD_MASK
            carry = full_result > WORD_MASK

            signed_result = to_signed(a) * to_signed(b)
            overflow = not (
                -32768 <= signed_result <= 32767
            )

        elif operation == "DIV":
            if b is None:
                raise ValueError("DIV requires two operands.")

            if b == 0:
                raise ZeroDivisionError(
                    "Division by zero."
                )

            result = a // b

        elif operation == "AND":
            if b is None:
                raise ValueError("AND requires two operands.")
            result = a & b

        elif operation == "OR":
            if b is None:
                raise ValueError("OR requires two operands.")
            result = a | b

        elif operation == "XOR":
            if b is None:
                raise ValueError("XOR requires two operands.")
            result = a ^ b

        elif operation == "CMP":
            if b is None:
                raise ValueError("CMP requires two operands.")

            result = (a - b) & WORD_MASK
            carry = a >= b

            signed_result = to_signed(a) - to_signed(b)
            overflow = not (
                -32768 <= signed_result <= 32767
            )

        elif operation == "INC":
            full_result = a + 1
            result = full_result & WORD_MASK
            carry = full_result > WORD_MASK
            overflow = a == 0x7FFF

        elif operation == "DEC":
            result = (a - 1) & WORD_MASK
            carry = a != 0
            overflow = a == 0x8000

        elif operation == "NOT":
            result = (~a) & WORD_MASK

        elif operation == "SHL":
            amount = 1 if b is None else b

            if amount < 0:
                raise ValueError("Shift amount cannot be negative.")

            if amount == 0:
                result = a
            elif amount >= WORD_BITS:
                result = 0
                carry = False
            else:
                carry = bool(
                    (a >> (WORD_BITS - amount)) & 1
                )
                result = (a << amount) & WORD_MASK

        elif operation == "SHR":
            amount = 1 if b is None else b

            if amount < 0:
                raise ValueError("Shift amount cannot be negative.")

            if amount == 0:
                result = a
            elif amount >= WORD_BITS:
                result = 0
                carry = False
            else:
                carry = bool(
                    (a >> (amount - 1)) & 1
                )
                result = a >> amount

        else:
            raise ValueError(
                f"Unsupported ALU operation: {operation}"
            )

        result &= WORD_MASK
        flags = self._flags(
            result,
            carry=carry,
            overflow=overflow,
        )

        return result, flags