l
"""Memory system for the REJ-16 processor."""

from .constants import (
    MEMORY_SIZE,
    WORD_MASK,
    BYTE_MASK,
    WORD_SIZE,
)


class MemoryError(Exception):
    """Base exception for REJ-16 memory errors."""


class MemoryAddressError(MemoryError):
    """Raised when an invalid memory address is accessed."""


class MemoryAlignmentError(MemoryError):
    """Raised when an invalid memory alignment is detected."""


class Memory:
    """Implements 64 KiB of REJ-16 unified memory."""

    def __init__(self, size=MEMORY_SIZE):
        if not isinstance(size, int) or size <= 0:
            raise ValueError("Memory size must be positive.")

        if size > MEMORY_SIZE:
            raise ValueError("Memory exceeds REJ-16 address space.")

        self.size = size
        self.data = bytearray(size)

    def _validate_address(self, address, width=1):
        if not isinstance(address, int):
            raise MemoryAddressError("Address must be an integer.")

        if address < 0 or address + width > self.size:
            raise MemoryAddressError(
                f"Memory access out of range: 0x{address:X}"
            )

    def read_byte(self, address):
        """Read one byte from memory."""
        self._validate_address(address)
        return self.data[address]

    def write_byte(self, address, value):
        """Write one byte to memory."""
        self._validate_address(address)

        if not isinstance(value, int):
            raise TypeError("Memory value must be an integer.")

        self.data[address] = value & BYTE_MASK

    def read_word(self, address):
        """Read a 16-bit little-endian word."""
        self._validate_address(address, WORD_SIZE)

        low = self.data[address]
        high = self.data[address + 1]

        return low | (high << 8)

    def write_word(self, address, value):
        """Write a 16-bit little-endian word."""
        self._validate_address(address, WORD_SIZE)

        if not isinstance(value, int):
            raise TypeError("Memory value must be an integer.")

        value &= WORD_MASK

        self.data[address] = value & BYTE_MASK
        self.data[address + 1] = (value >> 8) & BYTE_MASK

    def load_program(self, program, start_address=0x0200):
        """Load program bytes into memory."""
        if not isinstance(program, (bytes, bytearray, list)):
            raise TypeError(
                "Program must be bytes, bytearray, or a list."
            )

        program = bytes(program)

        if not isinstance(start_address, int):
            raise MemoryAddressError(
                "Program start address must be an integer."
            )

        if start_address < 0 or start_address + len(program) > self.size:
            raise MemoryAddressError(
                "Program does not fit in memory."
            )

        self.data[start_address:start_address + len(program)] = program

    def clear(self, start=0, end=None):
        """Clear a memory range."""
        if end is None:
            end = self.size

        if not isinstance(start, int) or not isinstance(end, int):
            raise MemoryAddressError("Invalid memory range.")

        if start < 0 or end < start or end > self.size:
            raise MemoryAddressError("Memory range is out of bounds.")

        self.data[start:end] = bytes(end - start)

    def dump(self, start=0, length=32):
        """Return a hexadecimal memory dump."""
        if not isinstance(length, int) or length < 0:
            raise ValueError("Length must be non-negative.")

        self._validate_address(start, length)

        return bytes(self.data[start:start + length])

    def __len__(self):
        return self.size

    def __repr__(self):
        return f"Memory(size={self.size} bytes)"
