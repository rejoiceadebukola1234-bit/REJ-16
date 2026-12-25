"""
REJ-16 Processor
Arithmetic Logic Unit (ALU)

Supported operations:

- ADD
- SUB
- MUL
- DIV
- AND
- OR
- XOR
- NOT
- INC
- DEC
- SHL
- SHR
- CMP

The ALU operates on 16-bit values.
"""

from .constants import (
WORD_MASK,
to_signed,
)

class ALU:
"""REJ-16 16-bit Arithmetic Logic Unit."""

def __init__(self):
    self.last_result = 0
    self.last_operation = None

# ======================================
# RESULT HANDLING
# ======================================

def _finish(self, operation, result, carry=False, overflow=False):
    """Finalize an ALU operation and calculate result flags."""

    result &= WORD_MASK

    self.last_result = result
    self.last_operation = operation

    return {
        "result": result,
        "zero": result == 0,
        "carry": bool(carry),
        "negative": bool(result & 0x8000),
        "overflow": bool(overflow),
    }

# ======================================
# ARITHMETIC OPERATIONS
# ======================================

def add(self, a: int, b: int) -> dict:
    """Perform 16-bit addition."""

    a &= WORD_MASK
    b &= WORD_MASK

    full_result = a + b
    result = full_result & WORD_MASK

    signed_result = to_signed(a) + to_signed(b)

    overflow = not (
        -32768 <= signed_result <= 32767
    )

    return self._finish(
        "ADD",
        result,
        carry=full_result > WORD_MASK,
        overflow=overflow,
    )

def sub(self, a: int, b: int) -> dict:
    """Perform 16-bit subtraction."""

    a &= WORD_MASK
    b &= WORD_MASK

    full_result = a - b
    result = full_result & WORD_MASK

    signed_result = to_signed(a) - to_signed(b)

    overflow = not (
        -32768 <= signed_result <= 32767
    )

    return self._finish(
        "SUB",
        result,
        carry=a >= b,
        overflow=overflow,
    )

def mul(self, a: int, b: int) -> dict:
    """Perform multiplication and keep the lower 16 bits."""

    a &= WORD_MASK
    b &= WORD_MASK

    full_result = a * b
    result = full_result & WORD_MASK

    signed_result = to_signed(a) * to_signed(b)

    overflow = not (
        -32768 <= signed_result <= 32767
    )

    return self._finish(
        "MUL",
        result,
        carry=full_result > WORD_MASK,
        overflow=overflow,
    )

def div(self, a: int, b: int) -> dict:
    """Perform unsigned integer division."""

    a &= WORD_MASK
    b &= WORD_MASK

    if b == 0:
        raise ZeroDivisionError(
            "REJ-16 division by zero."
        )

    result = a // b

    return self._finish(
        "DIV",
        result,
    )

# ======================================
# LOGICAL OPERATIONS
# ======================================

def bit_and(self, a: int, b: int) -> dict:
    """Perform bitwise AND."""

    return self._finish(
        "AND",
        (a & WORD_MASK) & (b & WORD_MASK),
    )

def bit_or(self, a: int, b: int) -> dict:
    """Perform bitwise OR."""

    return self._finish(
        "OR",
        (a & WORD_MASK) | (b & WORD_MASK),
    )

def bit_xor(self, a: int, b: int) -> dict:
    """Perform bitwise XOR."""

    return self._finish(
        "XOR",
        (a & WORD_MASK) ^ (b & WORD_MASK),
    )

def bit_not(self, a: int) -> dict:
    """Perform 16-bit bitwise NOT."""

    return self._finish(
        "NOT",
        (~a) & WORD_MASK,
    )

# ======================================
# SINGLE-REGISTER OPERATIONS
# ======================================

def inc(self, a: int) -> dict:
    """Increment a value by one."""

    a &= WORD_MASK

    return self._finish(
        "INC",
        a + 1,
        carry=a == WORD_MASK,
        overflow=a == 0x7FFF,
    )

def dec(self, a: int) -> dict:
    """Decrement a value by one."""

    a &= WORD_MASK

    return self._finish(
        "DEC",
        a - 1,
        carry=a != 0,
        overflow=a == 0x8000,
    )

# ======================================
# SHIFT OPERATIONS
# ======================================

def shl(self, a: int, count: int = 1) -> dict:
    """Shift a value left."""

    a &= WORD_MASK

    if not 0 <= count <= 31:
        raise ValueError(
            "Shift count must be between 0 and 31."
        )

    if count == 0:
        return self._finish("SHL", a)

    carry = False

    for _ in range(count):
        carry = bool(a & 0x8000)
        a = (a << 1) & WORD_MASK

    return self._finish(
        "SHL",
        a,
        carry=carry,
    )

def shr(self, a: int, count: int = 1) -> dict:
    """Perform logical right shift."""

    a &= WORD_MASK

    if not 0 <= count <= 31:
        raise ValueError(
            "Shift count must be between 0 and 31."
        )

    if count == 0:
        return self._finish("SHR", a)

    carry = False

    for _ in range(count):
        carry = bool(a & 0x0001)
        a >>= 1

    return self._finish(
        "SHR",
        a,
        carry=carry,
    )

# ======================================
# COMPARISON
# ======================================

def cmp(self, a: int, b: int) -> dict:
    """Compare two values using subtraction flags."""

    return self.sub(a, b)

# ======================================
# OPERATION DISPATCH
# ======================================

def execute(self, operation: str, a: int, b: int = 0) -> dict:
    """Execute an ALU operation by name."""

    operation = operation.upper()

    operations = {
        "ADD": lambda: self.add(a, b),
        "SUB": lambda: self.sub(a, b),
        "MUL": lambda: self.mul(a, b),
        "DIV": lambda: self.div(a, b),
        "AND": lambda: self.bit_and(a, b),
        "OR": lambda: self.bit_or(a, b),
        "XOR": lambda: self.bit_xor(a, b),
        "NOT": lambda: self.bit_not(a),
        "INC": lambda: self.inc(a),
        "DEC": lambda: self.dec(a),
        "SHL": lambda: self.shl(a, b),
        "SHR": lambda: self.shr(a, b),
        "CMP": lambda: self.cmp(a, b),
    }

    if operation not in operations:
        raise ValueError(
            f"Unsupported ALU operation: {operation}"
        )

    return operations[operation]()