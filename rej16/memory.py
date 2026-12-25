"""
REJ-16 Processor
Memory Management Unit (MMU)

Features:

- 64 KiB unified memory
- 8-bit memory access
- 16-bit memory access
- Little-endian byte ordering
- Address validation
- Program loading
- Memory inspection
  """

from .constants import (
MEMORY_SIZE,
MEMORY_START,
MEMORY_END,
WORD_MASK,
BYTE_MASK,
WORD_BYTES,
PROGRAM_START,
PROGRAM_END,
STACK_START,
STACK_END,
)

class MemoryError(Exception):
"""Base exception for REJ-16 memory errors."""

class MemoryAddressError(MemoryError):
"""Raised when a memory address is invalid."""

class MemoryAlignmentError(MemoryError):
"""Reserved for future alignment restrictions."""

class Memory:
"""Represents the REJ-16 unified memory system."""

def __init__(self):
    self.size = MEMORY_SIZE
    self.data = bytearray(self.size)

# ======================================
# ADDRESS VALIDATION
# ======================================

def validate_address(self, address: int):
    """Ensure an address is inside the memory space."""

    if not isinstance(address, int) or isinstance(address, bool):
        raise MemoryAddressError(
            f"Invalid memory address: {address}"
        )

    if not MEMORY_START <= address <= MEMORY_END:
        raise MemoryAddressError(
            f"Memory address out of range: {address:#06x}"
        )

def validate_range(self, address: int, size: int):
    """Validate a complete memory access."""

    if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
        raise MemoryAddressError(
            f"Invalid memory access size: {size}"
        )

    self.validate_address(address)

    if address + size > self.size:
        raise MemoryAddressError(
            f"Memory access exceeds address space: {address:#06x}"
        )

# ======================================
# BYTE OPERATIONS
# ======================================

def read_byte(self, address: int) -> int:
    """Read one byte from memory."""

    self.validate_address(address)

    return self.data[address]

def write_byte(self, address: int, value: int):
    """Write one byte into memory."""

    self.validate_address(address)

    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError("Memory values must be integers.")

    self.data[address] = value & BYTE_MASK

# ======================================
# WORD OPERATIONS
# ======================================

def read_word(self, address: int) -> int:
    """Read a 16-bit little-endian word."""

    self.validate_range(address, WORD_BYTES)

    low = self.data[address]
    high = self.data[address + 1]

    return low | (high << 8)

def write_word(self, address: int, value: int):
    """Write a 16-bit little-endian word."""

    self.validate_range(address, WORD_BYTES)

    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError("Memory values must be integers.")

    value &= WORD_MASK

    self.data[address] = value & BYTE_MASK
    self.data[address + 1] = (value >> 8) & BYTE_MASK

# ======================================
# MEMORY INITIALIZATION
# ======================================

def clear(self, value: int = 0):
    """Fill the complete memory with one byte value."""

    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError("Memory fill value must be an integer.")

    self.data[:] = bytes([value & BYTE_MASK]) * self.size

# ======================================
# PROGRAM LOADING
# ======================================

def load_program(
    self,
    program: bytes,
    start_address: int = PROGRAM_START,
):
    """Load a program into the designated program region."""

    if not isinstance(program, (bytes, bytearray)):
        raise TypeError("Program must be bytes or bytearray.")

    if not isinstance(start_address, int) or isinstance(start_address, bool):
        raise MemoryAddressError("Invalid program start address.")

    if not PROGRAM_START <= start_address <= PROGRAM_END:
        raise MemoryAddressError(
            "Program start address is outside program memory."
        )

    end_address = start_address + len(program)

    if end_address > PROGRAM_END + 1:
        raise MemoryAddressError(
            "Program exceeds the available program memory region."
        )

    self.data[start_address:end_address] = program

# ======================================
# MEMORY INSPECTION
# ======================================

def read_bytes(self, address: int, size: int) -> bytes:
    """Read a sequence of bytes."""

    self.validate_range(address, size)

    return bytes(self.data[address:address + size])

def dump(self, start: int = 0, end: int = 255) -> str:
    """Return a hexadecimal memory dump."""

    self.validate_address(start)
    self.validate_address(end)

    if end < start:
        raise MemoryAddressError(
            "End address cannot be smaller than start address."
        )

    lines = []

    for address in range(start, end + 1, 16):
        chunk = self.data[address:min(address + 16, end + 1)]

        hex_values = " ".join(
            f"{value:02X}" for value in chunk
        )

        lines.append(
            f"{address:04X}: {hex_values}"
        )

    return "\n".join(lines)

def __repr__(self):
    return (
        f"REJ-16 Memory("
        f"size={self.size} bytes, "
        f"capacity={self.size // 1024} KiB)"
    )